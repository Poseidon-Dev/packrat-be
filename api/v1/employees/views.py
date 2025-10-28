# views.py
from django.db.models import Q, Count
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination

from employees.models import Employee, EmployeeStatus
from .serializers import EmployeeSerializer, EmployeeStatusSerializer, EmployeeStatusWithCountSerializer
from .filters import EmployeeFilterSet

# Facet helpers/services
from .helpers import parse_dashboard_filters, base_employee_q
from .services import (
    validate_status_for_facets,
    employee_status_facets,
    department_facets,  
    business_unit_facets,
    compute_status_counts,
    employee_status_facets_dashboard,
    department_facets_dashboard,
    business_unit_facets_dashboard,
)

class CustomPageNumberPagination(PageNumberPagination):
    page_size = 100  # Default page size
    page_size_query_param = 'page_size'  # Allow client to override page size
    max_page_size = 1000  # Maximum page size allowed


class EmployeeViewSet(viewsets.ModelViewSet):
    """
    - List/CRUD employees with your full EmployeeFilterSet surface
    - Default list excludes 'Retired' unless ?include_retired=true
    - /dashboard_data returns status buckets (active/inactive/retired) that ALWAYS appear,
      filtered only by extended facets (e.g., department, business unit) — never “black-holed”
      by include_retired or a bad status filter.
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    filterset_class = EmployeeFilterSet
    filter_backends = [DjangoFilterBackend]
    pagination_class = CustomPageNumberPagination

    search_fields = [
        'first_name', 'last_name', 'email',
        'employee_id', 'department', 'position'
    ]
    ordering_fields = [
        'first_name', 'last_name', 'employee_status__display_order', 'employee_status__value',
        'created_date', 'updated_date', 'hire_date'
    ]
    ordering = ['employee_status__display_order', 'last_name', 'first_name']

    def get_queryset(self):
        """
        Main list behavior: include all employees by default, sorted by employee status.
        Retired employees will appear at the end due to sorting and won't be visible in normal pagination.
        """
        qs = super().get_queryset()
        # Include all employees by default - retired will be sorted to the end
        return qs

    # ---------- Dashboard: status counts that always include all three buckets ----------

    @action(detail=False, methods=['get'], url_path='dashboard_data', url_name='dashboard_data')
    def dashboard_data(self, request):
        """
        Dashboard payload with extended filtering (facet-safe):
        - status_counts: active/inactive/retired/total (always present, zero-safe)
        - employee_statuses: active statuses with counts of ACTIVE, non-retired employees (no zeros)
        - departments: departments with counts of ACTIVE, non-retired employees (no zeros)
        - business_units: BUs with counts of ACTIVE, non-retired employees (no zeros)

        Only extended filters (dept/BU/advanced) narrow the data here.
        We intentionally ignore include_retired and direct status filters for dashboard math.
        """
        filters = parse_dashboard_filters(request)

        payload = {
            "employee_statuses": compute_status_counts(filters),
            # "employee_statuses": employee_status_facets_dashboard(filters),
            "departments": [
                {"department": r["department"], "employee_count": r["employee_count"]}
                for r in department_facets_dashboard(filters)
            ],
            "business_units": business_unit_facets_dashboard(filters),
        }
        return Response(payload)

# ───────────────────────────────────────────────────────────────
# EMPLOYEE STATUS VIEWSET
# ───────────────────────────────────────────────────────────────

class EmployeeStatusViewSet(viewsets.ReadOnlyModelViewSet):
    """
    View and analyze EmployeeStatus records.
    Includes a /statuses_with_counts/ endpoint returning
    all active statuses annotated with employee counts.
    """
    queryset = EmployeeStatus.objects.all()
    serializer_class = EmployeeStatusSerializer
    filter_backends = [DjangoFilterBackend]
    pagination_class = None  # usually no need to paginate statuses

    @action(detail=False, methods=['get'], url_path='with_counts', url_name='with_counts')
    def statuses_with_counts(self, request):
        """
        Return all active EmployeeStatus entries with counts of active employees.
        """
        filters = parse_dashboard_filters(request)
        ignore_bad_status = not validate_status_for_facets(filters.employee_status_value or "")
        statuses = employee_status_facets(filters, ignore_status_filter_for_facets=ignore_bad_status)
        return Response(EmployeeStatusWithCountSerializer(statuses, many=True).data)