# services.py
from typing import List, Dict
from django.db.models import Count, Q, Value
from django.db.models.functions import Coalesce

from employees.models import Employee, EmployeeStatus

from .helpers import DashboardFilters, facet_q_excluding, build_dashboard_base_q, strip_status_predicates

def validate_status_for_facets(status_value: str) -> bool:
    """Return True if status_value corresponds to an active EmployeeStatus."""
    if not status_value:
        return False
    return EmployeeStatus.objects.filter(value__iexact=status_value, is_active=True).exists()

def employee_status_facets(filters: DashboardFilters, ignore_status_filter_for_facets: bool) -> List[Dict]:
    """
    Count ACTIVE employees per active status (no zeros).
    For facet correctness: apply all other filters EXCEPT 'status' itself.
    If the incoming status is invalid/inactive, ignore it for facets by setting `ignore_status_filter_for_facets=True`.
    """
    facet_q = facet_q_excluding(filters, exclude="status")

    # optionally add a valid status filter from request to MAIN list queries elsewhere, but NOT here
    # If you wanted “other filters except status”, we already did that above.

    # annotate on EmployeeStatus -> Count of related employees matching facet_q
    # Use the filtered Count pattern:
    counts = (
        EmployeeStatus.objects
        .filter(is_active=True)
        .annotate(
            employee_count=Count(
                "employee",
                filter=Q(employee__employee_status__value__isnull=False) &
                        # facet_q may include department/business_unit/advanced;
                        # embed them by repeating the conditions:
                        # translate facet_q conditions to `employee__...` form
                        # (Django merges Q trees; we can directly AND the Qs prefixed)
                        # Trick: rewrite field names by adding 'employee__'
                        # We'll just include the common ones explicitly:
                        # - department, business_unit_id, Retired exclusion are already in Q above, but here we need them as employee__*
                        Q(employee__department__icontains=filters.department) if filters.department else Q() &
                        (Q(employee__business_unit_id=filters.business_unit_id) if filters.business_unit_id is not None else Q()) &
                        (~Q(employee__employee_status__value__iexact="Retired") if not filters.include_retired else Q())
            )
        )
        .filter(employee_count__gt=0)
        .order_by("display_order", "label")
        .values("id", "value", "label", "description", "is_active", "display_order", "employee_count")
    )
    return list(counts)

def department_facets(filters: DashboardFilters) -> List[Dict]:
    """
    Distinct departments among ACTIVE employees given all filters EXCEPT department itself,
    and show counts (no blanks).
    """
    facet_q = facet_q_excluding(filters, exclude="department")
    rows = (
        Employee.objects
        .filter(facet_q)
        .exclude(department__isnull=True)
        .exclude(department__exact="")
        .values("department")
        .annotate(employee_count=Count("id"))
        .filter(employee_count__gt=0)
        .order_by("department")
    )
    return [{"department": r["department"], "employee_count": r["employee_count"]} for r in rows]

def business_unit_facets(filters: DashboardFilters) -> List[Dict]:
    """
    Distinct business units among ACTIVE employees given all filters EXCEPT business_unit itself,
    and show counts (no blanks).
    """
    facet_q = facet_q_excluding(filters, exclude="business_unit")
    rows = (
        Employee.objects
        .filter(facet_q)
        .exclude(business_unit__isnull=True)
        .values("business_unit__id", "business_unit__name")
        .annotate(employee_count=Count("id"))
        .filter(employee_count__gt=0)
        .order_by("business_unit__name")
    )
    return [
        {
            "id": r["business_unit__id"],
            "name": r["business_unit__name"],
            "employee_count": r["employee_count"],
        }
        for r in rows
    ]

def compute_status_counts(filters):
    """
    Return active/inactive/retired/total for the dashboard.
    Dashboard intentionally ignores employee_status filters to show all status counts.
    Definitions:
      - active   : employee_status.value == 'Active'
      - inactive : employee_status.value == 'Inactive'
      - retired  : employee_status.value == 'Retired'
    """
    base_q = build_dashboard_base_q(filters)
    
    # Dashboard intentionally ignores employee_status filters
    # This allows the dashboard to show all status counts regardless of status filter

    agg = Employee.objects.filter(base_q).aggregate(
        active=Count('id', filter=Q(employee_status__value__iexact='Active')),
        inactive=Count('id', filter=Q(employee_status__value__iexact='Inactive')),
        retired=Count('id', filter=Q(employee_status__value__iexact='Retired')),
    )
    active = agg.get('active') or 0
    inactive = agg.get('inactive') or 0
    retired = agg.get('retired') or 0
    return {
        "active": active,
        "inactive": inactive,
        "retired": retired,
        "total": active + inactive + retired,
        "filter_key": "employee_status",  # The key to use when filtering by status
        "status_values": {
            "active": "Active",
            "inactive": "Inactive", 
            "retired": "Retired"
        }
    }
    
    # services.py (optional convenience wrappers)
def employee_status_facets_dashboard(filters):
    """
    Status facet:
      - Applies extended filters (dept/BU/advanced) BUT strips any status predicates
      - Counts ACTIVE, non-retired employees per ACTIVE status
      - Returns only statuses with count > 0 (your previous behavior)
    """
    # Build base from extended filters
    base_q = build_dashboard_base_q(filters)
    # Strip any incoming status-specific predicates so we don't self-filter the facet
    base_q = strip_status_predicates(base_q)

    # Active, non-retired employees only (for this facet)
    not_retired = ~Q(employee_status__value__iexact="Retired")
    facet_q = base_q & not_retired

    # One query: group employees by their active status FK
    rows = (
        Employee.objects
        .filter(facet_q)
        .filter(employee_status__is_active=True)
        .exclude(employee_status__value__iexact="Retired")
        .values(
            "employee_status__id",
            "employee_status__value",
            "employee_status__label",
            "employee_status__description",
            "employee_status__display_order",
        )
        .annotate(employee_count=Count("id"))
        .filter(employee_count__gt=0)
        .order_by("employee_status__display_order", "employee_status__label")
    )

    # Shape the response
    return [
        {
            "id": r["employee_status__id"],
            "value": r["employee_status__value"],
            "label": r["employee_status__label"],
            "description": r["employee_status__description"],
            "display_order": r["employee_status__display_order"],
            "employee_count": r["employee_count"],
        }
        for r in rows
    ]

def department_facets_dashboard(filters):
    base_q = build_dashboard_base_q(filters) & ~Q(employee_status__value__iexact='Retired')
    return list(
        Employee.objects.filter(base_q)
        .exclude(department__isnull=True).exclude(department__exact='')
        .values('department')
        .annotate(employee_count=Count('id'))
        .filter(employee_count__gt=0)
        .order_by('department')
    )

def business_unit_facets_dashboard(filters):
    base_q = build_dashboard_base_q(filters) & ~Q(employee_status__value__iexact='Retired')
    rows = (
        Employee.objects.filter(base_q)
        .exclude(business_unit__isnull=True)
        .values('business_unit__id', 'business_unit__name')
        .annotate(employee_count=Count('id'))
        .filter(employee_count__gt=0)
        .order_by('business_unit__name')
    )
    return [
        {"id": r["business_unit__id"], "name": r["business_unit__name"], "employee_count": r["employee_count"]}
        for r in rows
    ]