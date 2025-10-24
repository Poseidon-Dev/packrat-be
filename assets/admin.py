from django.contrib import admin
from .models import AssetType, AssetTypeGroup, AssetStatus, AssetStatusGrouping, AssetModel, AccessoryType, AccessoryGrouping

@admin.register(AssetType)
class AssetTypeAdmin(admin.ModelAdmin):
    list_display = ['id', 'label', 'value', 'is_active', 'display_order', 'is_accessory']
    list_filter = ['is_active', 'is_accessory']
    search_fields = ['label', 'value', 'description']
    ordering = ['display_order', 'label']

@admin.register(AssetTypeGroup)
class AssetTypeGroupAdmin(admin.ModelAdmin):
    list_display = ['id', 'group_name', 'asset_type', 'is_active', 'display_order']
    list_filter = ['is_active', 'asset_type']
    search_fields = ['group_name']
    ordering = ['display_order', 'group_name']

@admin.register(AssetStatus)
class AssetStatusAdmin(admin.ModelAdmin):
    list_display = ['id', 'label', 'value', 'is_active', 'display_order', 'color', 'is_final_status']
    list_filter = ['is_active', 'is_final_status', 'requires_approval']
    search_fields = ['label', 'value', 'description']
    ordering = ['display_order', 'label']

@admin.register(AssetStatusGrouping)
class AssetStatusGroupingAdmin(admin.ModelAdmin):
    list_display = ['id', 'group_name', 'asset_status', 'is_active', 'display_order']
    list_filter = ['is_active', 'asset_status']
    search_fields = ['group_name']
    ordering = ['display_order', 'group_name']

@admin.register(AssetModel)
class AssetModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'manufacturer_id', 'asset_type', 'model_number', 'is_active']
    list_filter = ['is_active', 'asset_type']
    search_fields = ['name', 'manufacturer_id', 'model_number', 'description']
    ordering = ['name']

@admin.register(AccessoryType)
class AccessoryTypeAdmin(admin.ModelAdmin):
    list_display = ['id', 'label', 'value', 'is_active', 'display_order']
    list_filter = ['is_active']
    search_fields = ['label', 'value', 'description']
    ordering = ['display_order', 'label']

@admin.register(AccessoryGrouping)
class AccessoryGroupingAdmin(admin.ModelAdmin):
    list_display = ['id', 'asset_id', 'accessory_type', 'quantity', 'status', 'assigned_date']
    list_filter = ['status', 'accessory_type']
    search_fields = ['asset_id', 'accessory_type__label']
    ordering = ['-assigned_date']