# helpers.py
from dataclasses import dataclass
from typing import Dict, Optional, Tuple, List
from django.db.models import Q

@dataclass
class DashboardFilters:
    employee_status_value: Optional[str] = None  # case-insensitive 'value' from EmployeeStatus
    department: Optional[str] = None
    business_unit_id: Optional[int] = None
    include_retired: bool = False
    # everything else (advanced filters) goes here as Q
    advanced_q: Q = Q()

def parse_bool(val: Optional[str], default: bool = False) -> bool:
    if val is None:
        return default
    return str(val).strip().lower() in {"1", "true", "yes", "y", "on"}

def parse_dashboard_filters(request) -> DashboardFilters:
    qs = request.query_params

    # primary toggles/known params
    include_retired = parse_bool(qs.get("include_retired"), default=False)

    employee_status_value = qs.get("employee_status")  # we'll validate later
    department = qs.get("department")
    business_unit = qs.get("business_unit")  # could be id or name; prefer id if your model uses it

    # Build a conservative advanced filter Q:
    # Allow ONLY a whitelist of fields/lookups to prevent arbitrary field injection.
    # Extend as needed.
    allowed_prefixes = {
        "first_name", "last_name", "email", "employee_id",
        "department", "position",
        "business_unit__name", "business_unit__id",
        "hire_date", "created_date", "updated_date",
    }
    allowed_lookups = {"exact", "iexact", "icontains", "in", "gt", "gte", "lt", "lte", "ne", "not_in", "not_icontains"}

    advanced_q = Q()
    for key, value in qs.items():
        if key in {"include_retired", "employee_status", "department", "business_unit"}:
            continue
        if "__" in key:
            parts = key.split("__")
            field = "__".join(parts[:-1])
            lookup = parts[-1]
        else:
            field = key
            lookup = "exact"

        if not any(field == p or field.startswith(p + "__") for p in allowed_prefixes):
            continue
        if lookup not in allowed_lookups and lookup != "exact":
            continue

        if lookup == "ne":
            advanced_q &= ~Q(**{field: value})
        elif lookup == "not_icontains":
            advanced_q &= ~Q(**{f"{field}__icontains": value})
        elif lookup == "not_in":
            vals = [v.strip() for v in value.split(",")]
            advanced_q &= ~Q(**{f"{field}__in": vals})
        elif lookup == "in":
            vals = [v.strip() for v in value.split(",")]
            advanced_q &= Q(**{f"{field}__in": vals})
        elif lookup in {"gt", "gte", "lt", "lte", "iexact", "icontains"}:
            advanced_q &= Q(**{f"{field}__{lookup}": value})
        else:
            advanced_q &= Q(**{field: value})

    # Normalize business_unit to id - handle both string and integer IDs
    business_unit_id = business_unit if business_unit is not None else None

    return DashboardFilters(
        employee_status_value=employee_status_value,
        department=department,
        business_unit_id=business_unit_id,
        include_retired=include_retired,
        advanced_q=advanced_q,
    )

def base_employee_q(filters: DashboardFilters) -> Q:
    """
    'Active employees' base rule:
    - Exclude status 'Retired' unless include_retired=True
    - Include all other statuses (Active, Inactive)
    """
    q = Q()
    if not filters.include_retired:
        # Use foreign key status field
        q &= ~Q(employee_status__value__iexact="Retired")
    # Apply department filter if present (contains)
    if filters.department:
        q &= Q(department__icontains=filters.department)

    # Apply business unit filter
    if filters.business_unit_id is not None:
        q &= Q(business_unit=filters.business_unit_id)

    # Let advanced_q apply last
    q &= filters.advanced_q
    return q

def facet_q_excluding(filters: DashboardFilters, exclude: str) -> Q:
    """
    Build a Q for facet counting that excludes the facet's own dimension filter.
    exclude in {'status','department','business_unit'}
    Also, do NOT apply invalid/inactive status filters to facets (handled in the view after we validate).
    """
    q = Q()
    if not filters.include_retired:
        q &= ~Q(employee_status__value__iexact="Retired")

    if exclude != "department" and filters.department:
        q &= Q(department__icontains=filters.department)

    if exclude != "business_unit" and filters.business_unit_id is not None:
        q &= Q(business_unit=filters.business_unit_id)

    # advanced filters may refer to anything; if they include the excluded facet field, we still let it through,
    # but you can strip it similarly if you want stricter “self-exclusion”.
    q &= filters.advanced_q
    return q

def build_dashboard_base_q(filters) -> Q:
    """
    Base filter for the dashboard that applies ONLY 'extended' filters
    (e.g., department, business_unit, plus your advanced_q if you want),
    and intentionally avoids status/is_active logic.
    """
    q = Q()
    if filters.department:
        q &= Q(department__icontains=filters.department)
    if filters.business_unit_id is not None:
        q &= Q(business_unit=filters.business_unit_id)
    # If you want first/last/email/position/etc. to also narrow the dashboard,
    # keep advanced_q; if not, remove the next line.
    q &= filters.advanced_q
    return q


_STATUS_KEYS = (
    "status",                          # if you have a denormalized text field
    "employee_status",                 # FK
    "employee_status__value",          # FK -> value
    "employee_status__label",
    "employee_status__id",
)

def strip_status_predicates(q: Q) -> Q:
    """
    Return a copy of Q with any predicates that target employee status removed.
    Handles nested Q trees (& / |).
    """
    if not isinstance(q, Q):
        return q

    negated = q.negated
    connector = q.connector
    new_children = []

    for child in q.children:
        if isinstance(child, Q):
            cleaned = strip_status_predicates(child)
            # keep only non-empty Qs
            if cleaned.children:
                new_children.append(cleaned)
        else:
            # child is a (key, value) tuple
            key, _ = child
            # If the left side targets status, drop it
            if any(key == k or key.startswith(k + "__") for k in _STATUS_KEYS):
                continue
            new_children.append(child)

    cleaned_q = Q()
    cleaned_q.connector = connector
    cleaned_q.negated = negated
    cleaned_q.children = new_children
    return cleaned_q