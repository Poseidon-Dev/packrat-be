# filters.py
from django_filters import FilterSet, CharFilter, NumberFilter
from django.db.models import Q

from employees.models import Employee

class EmployeeFilterSet(FilterSet):
    # --- Status (value on FK) ---
    status = CharFilter(field_name="employee_status__value", lookup_expr="iexact")
    status__ne = CharFilter(field_name="employee_status__value", lookup_expr="ne")
    status__in = CharFilter(field_name="employee_status__value", lookup_expr="in")
    status__not_in = CharFilter(field_name="employee_status__value", lookup_expr="not_in")
    
    # --- Employee Status (alias for status) ---
    employee_status = CharFilter(field_name="employee_status__value", lookup_expr="iexact")
    employee_status__ne = CharFilter(field_name="employee_status__value", lookup_expr="ne")
    employee_status__in = CharFilter(field_name="employee_status__value", lookup_expr="in")
    employee_status__not_in = CharFilter(field_name="employee_status__value", lookup_expr="not_in")

    # --- Business Unit (id exact) + name searches ---
    business_unit = CharFilter(field_name="business_unit", lookup_expr="exact")  # id
    business_unit__name = CharFilter(field_name="business_unit__name", lookup_expr="icontains")
    business_unit__name__icontains = CharFilter(field_name="business_unit__name", lookup_expr="icontains")
    business_unit__name__not_icontains = CharFilter(field_name="business_unit__name", lookup_expr="not_icontains")
    business_unit__name__ne = CharFilter(field_name="business_unit__name", lookup_expr="ne")
    business_unit__name__in = CharFilter(field_name="business_unit__name", lookup_expr="in")
    business_unit__name__not_in = CharFilter(field_name="business_unit__name", lookup_expr="not_in")

    # --- Department ---
    department = CharFilter(field_name="department", lookup_expr="icontains")
    department__icontains = CharFilter(field_name="department", lookup_expr="icontains")
    department__not_icontains = CharFilter(field_name="department", lookup_expr="not_icontains")
    department__ne = CharFilter(field_name="department", lookup_expr="ne")
    department__in = CharFilter(field_name="department", lookup_expr="in")
    department__not_in = CharFilter(field_name="department", lookup_expr="not_in")

    # --- Names ---
    first_name = CharFilter(field_name="first_name", lookup_expr="icontains")
    first_name__icontains = CharFilter(field_name="first_name", lookup_expr="icontains")
    first_name__not_icontains = CharFilter(field_name="first_name", lookup_expr="not_icontains")
    first_name__ne = CharFilter(field_name="first_name", lookup_expr="ne")
    first_name__in = CharFilter(field_name="first_name", lookup_expr="in")
    first_name__not_in = CharFilter(field_name="first_name", lookup_expr="not_in")

    last_name = CharFilter(field_name="last_name", lookup_expr="icontains")
    last_name__icontains = CharFilter(field_name="last_name", lookup_expr="icontains")
    last_name__not_icontains = CharFilter(field_name="last_name", lookup_expr="not_icontains")
    last_name__ne = CharFilter(field_name="last_name", lookup_expr="ne")
    last_name__in = CharFilter(field_name="last_name", lookup_expr="in")
    last_name__not_in = CharFilter(field_name="last_name", lookup_expr="not_in")

    # --- Email ---
    email = CharFilter(field_name="email", lookup_expr="icontains")
    email__icontains = CharFilter(field_name="email", lookup_expr="icontains")
    email__not_icontains = CharFilter(field_name="email", lookup_expr="not_icontains")
    email__ne = CharFilter(field_name="email", lookup_expr="ne")
    email__in = CharFilter(field_name="email", lookup_expr="in")
    email__not_in = CharFilter(field_name="email", lookup_expr="not_in")

    # --- Employee ID ---
    employee_id = CharFilter(field_name="employee_id", lookup_expr="icontains")
    employee_id__icontains = CharFilter(field_name="employee_id", lookup_expr="icontains")
    employee_id__not_icontains = CharFilter(field_name="employee_id", lookup_expr="not_icontains")
    employee_id__ne = CharFilter(field_name="employee_id", lookup_expr="ne")
    employee_id__in = CharFilter(field_name="employee_id", lookup_expr="in")
    employee_id__not_in = CharFilter(field_name="employee_id", lookup_expr="not_in")

    # --- Position ---
    position = CharFilter(field_name="position", lookup_expr="icontains")
    position__icontains = CharFilter(field_name="position", lookup_expr="icontains")
    position__not_icontains = CharFilter(field_name="position", lookup_expr="not_icontains")
    position__ne = CharFilter(field_name="position", lookup_expr="ne")
    position__in = CharFilter(field_name="position", lookup_expr="in")
    position__not_in = CharFilter(field_name="position", lookup_expr="not_in")

    # --- Full Name (computed field) ---
    full_name = CharFilter(method='filter_full_name')
    full_name__icontains = CharFilter(method='filter_full_name_icontains')
    full_name__not_icontains = CharFilter(method='filter_full_name_not_icontains')
    full_name__ne = CharFilter(method='filter_full_name_ne')

    def filter_full_name(self, queryset, name, value):
        """Filter by exact full name match"""
        if not value:
            return queryset
        return queryset.filter(
            Q(first_name__iexact=value) | Q(last_name__iexact=value) |
            Q(first_name__icontains=value) | Q(last_name__icontains=value)
        )

    def filter_full_name_icontains(self, queryset, name, value):
        """Filter by full name contains"""
        if not value:
            return queryset
        return queryset.filter(
            Q(first_name__icontains=value) | Q(last_name__icontains=value)
        )

    def filter_full_name_not_icontains(self, queryset, name, value):
        """Filter by full name does not contain"""
        if not value:
            return queryset
        return queryset.exclude(
            Q(first_name__icontains=value) | Q(last_name__icontains=value)
        )

    def filter_full_name_ne(self, queryset, name, value):
        """Filter by full name not equal"""
        if not value:
            return queryset
        return queryset.exclude(
            Q(first_name__iexact=value) | Q(last_name__iexact=value)
        )

    class Meta:
        model = Employee
        fields = []  # we declare explicit filters above
