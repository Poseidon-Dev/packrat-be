from rest_framework import serializers
from assets.models import AssetType, AssetTypeGroup, AssetStatus, AssetStatusGrouping, AssetModel, AccessoryType, AccessoryGrouping, Asset
from simple_history.models import HistoricalRecords

class AssetTypeSerializer(serializers.ModelSerializer):
    asset_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = AssetType
        fields = '__all__'

class AssetTypeGroupSerializer(serializers.ModelSerializer):
    asset_type = AssetTypeSerializer(read_only=True)
    asset_type_id = serializers.CharField(write_only=True)
    
    class Meta:
        model = AssetTypeGroup
        fields = '__all__'

class AssetStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssetStatus
        fields = '__all__'

class AssetStatusGroupingSerializer(serializers.ModelSerializer):
    asset_status = AssetStatusSerializer(read_only=True)
    asset_status_id = serializers.CharField(write_only=True)
    
    class Meta:
        model = AssetStatusGrouping
        fields = '__all__'

class AssetModelSerializer(serializers.ModelSerializer):
    manufacturer_name = serializers.CharField(source='manufacturer.name', read_only=True)

    class Meta:
        model = AssetModel
        fields = '__all__'


class AccessoryTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessoryType
        fields = '__all__'

class AccessoryGroupingSerializer(serializers.ModelSerializer):
    accessory_type = AccessoryTypeSerializer(read_only=True)
    accessory_type_id = serializers.CharField(write_only=True)
    
    class Meta:
        model = AccessoryGrouping
        fields = '__all__'

class AssetSerializer(serializers.ModelSerializer):
    # Basic related names
    manufacturer_name = serializers.CharField(source='manufacturer.name', read_only=True)
    asset_model_name = serializers.CharField(source='asset_model.name', read_only=True)
    business_unit_name = serializers.CharField(source='business_unit.name', read_only=True)
    device_quality = serializers.CharField(source='device_quality.id', read_only=True)
    device_quality_name = serializers.CharField(source='device_quality.label', read_only=True)
    assigned_to_name = serializers.CharField(source='assigned_to.first_name', read_only=True)
    assigned_to_last_name = serializers.CharField(source='assigned_to.last_name', read_only=True)
    assigned_to_email = serializers.CharField(source='assigned_to.email', read_only=True)
    
    # History data - removed to prevent JSON serialization issues
    # history = serializers.SerializerMethodField()
    
    # Explicit writable fields for updates
    asset_model_id = serializers.CharField(write_only=True, required=False)
    assigned_to_id = serializers.CharField(write_only=True, required=False)
    business_unit_id = serializers.CharField(write_only=True, required=False)
    manufacturer_id = serializers.CharField(write_only=True, required=False)
    # Expose device_quality_id for both read and write
    # device_quality_id = serializers.CharField(source='device_quality_id', required=False)
    
    # Full related objects for complete detail view (read-only)
    manufacturer_detail = serializers.SerializerMethodField()
    asset_model_detail = serializers.SerializerMethodField()
    business_unit_detail = serializers.SerializerMethodField()
    device_quality_detail = serializers.SerializerMethodField()
    assigned_to_detail = serializers.SerializerMethodField()
    
    def get_manufacturer_detail(self, obj):
        if obj.manufacturer:
            return {
                'id': obj.manufacturer.id,
                'name': obj.manufacturer.name,
                'code': obj.manufacturer.code,
                'website': obj.manufacturer.website,
                'is_active': obj.manufacturer.is_active
            }
        return None
    
    def get_asset_model_detail(self, obj):
        if obj.asset_model:
            return {
                'id': obj.asset_model.id,
                'name': obj.asset_model.name,
                'model_number': obj.asset_model.model_number,
                'manufacturer_id': getattr(obj.asset_model, 'manufacturer_id', None),
                'manufacturer_name': obj.asset_model.manufacturer.name if getattr(obj.asset_model, 'manufacturer', None) else None,
                'asset_type': obj.asset_model.asset_type.value if hasattr(obj.asset_model.asset_type, 'value') else str(obj.asset_model.asset_type) if obj.asset_model.asset_type else None,
                'is_active': obj.asset_model.is_active
            }
        return None
    
    def get_business_unit_detail(self, obj):
        if obj.business_unit:
            return {
                'id': obj.business_unit.id,
                'name': obj.business_unit.name,
                'code': obj.business_unit.code,
                'description': obj.business_unit.description,
                'is_active': obj.business_unit.is_active
            }
        return None
    
    def get_device_quality_detail(self, obj):
        if obj.device_quality:
            return {
                'id': obj.device_quality.id,
                'label': obj.device_quality.label,
                'value': obj.device_quality.value,
                'description': obj.device_quality.description,
                'color': obj.device_quality.color,
                'is_active': obj.device_quality.is_active
            }
        return None
    
    def get_assigned_to_detail(self, obj):
        if obj.assigned_to:
            return {
                'id': obj.assigned_to.id,
                'employee_id': obj.assigned_to.employee_id,
                'first_name': obj.assigned_to.first_name,
                'last_name': obj.assigned_to.last_name,
                'email': obj.assigned_to.email,
                'phone': obj.assigned_to.phone,
                'position': obj.assigned_to.position,
                'department': obj.assigned_to.department,
                'business_unit': obj.assigned_to.business_unit.id if obj.assigned_to.business_unit else None,
                'employee_status': obj.assigned_to.employee_status.value if obj.assigned_to.employee_status else None,
                'employee_status_label': obj.assigned_to.employee_status.label if obj.assigned_to.employee_status else None
            }
        return None
    
    # History methods removed to prevent JSON serialization issues
    # def get_history(self, obj):
    #     """Get the history of changes for this asset"""
    #     history_records = obj.history.all()[:10]  # Get last 10 history records
    #     return [
    #         {
    #             'id': record.history_id,
    #             'history_date': record.history_date,
    #             'history_type': record.history_type,
    #             'history_user': record.history_user_id if hasattr(record, 'history_user_id') else None,
    #             'changes': self._get_changes(record) if hasattr(record, 'diff_against') else {}
    #         }
    #         for record in history_records
    #     ]
    # 
    # def _get_changes(self, record):
    #     """Extract changes between this record and the previous one"""
    #     try:
    #         if hasattr(record, 'diff_against'):
    #             prev_record = record.get_previous_by_history_date()
    #             if prev_record:
    #                 return record.diff_against(prev_record)
    #     except:
    #         pass
    #     return {}
    
    def create(self, validated_data):
        # Handle ID fields by converting them to proper foreign key assignments
        asset_model_id = validated_data.pop('asset_model_id', None)
        assigned_to_id = validated_data.pop('assigned_to_id', None)
        business_unit_id = validated_data.pop('business_unit_id', None)
        manufacturer_id = validated_data.pop('manufacturer_id', None)
        device_quality_id = validated_data.pop('device_quality_id', None)
        
        asset = Asset.objects.create(**validated_data)
        
        # Set foreign key relationships by resolving the IDs
        if asset_model_id:
            try:
                from assets.models import AssetModel
                asset_model = AssetModel.objects.get(id=asset_model_id)
                asset.asset_model = asset_model
                print(f"Serializer: Set asset_model to {asset_model.name} (ID: {asset_model.id})")
            except AssetModel.DoesNotExist:
                print(f"Serializer: AssetModel {asset_model_id} not found")
        
        if assigned_to_id:
            try:
                from employees.models import Employee
                employee = Employee.objects.get(id=assigned_to_id)
                asset.assigned_to = employee
                print(f"Serializer: Set assigned_to to {employee.first_name} {employee.last_name} (ID: {employee.id})")
            except Employee.DoesNotExist:
                print(f"Serializer: Employee {assigned_to_id} not found")
        
        if business_unit_id:
            try:
                from business_units.models import BusinessUnit
                business_unit = BusinessUnit.objects.get(id=business_unit_id)
                asset.business_unit = business_unit
                print(f"Serializer: Set business_unit to {business_unit.name} (ID: {business_unit.id})")
            except BusinessUnit.DoesNotExist:
                print(f"Serializer: BusinessUnit {business_unit_id} not found")
        
        if manufacturer_id:
            try:
                from manufacturers.models import Manufacturer
                manufacturer = Manufacturer.objects.get(id=manufacturer_id)
                asset.manufacturer = manufacturer
                print(f"Serializer: Set manufacturer to {manufacturer.name} (ID: {manufacturer.id})")
            except Manufacturer.DoesNotExist:
                print(f"Serializer: Manufacturer {manufacturer_id} not found")
        
        if device_quality_id:
            try:
                from manufacturers.models import DeviceQuality
                device_quality = DeviceQuality.objects.get(id=device_quality_id)
                asset.device_quality = device_quality
                print(f"Serializer: Set device_quality to {device_quality.label} (ID: {device_quality.id})")
            except DeviceQuality.DoesNotExist:
                print(f"Serializer: DeviceQuality {device_quality_id} not found")
        
        asset.save()
        return asset
    
    def update(self, instance, validated_data):
        # Handle asset_model_id separately
        asset_model_id = validated_data.pop('asset_model_id', None)
        
        # Update the instance with the remaining fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        # Set asset_model if provided
        if asset_model_id is not None:
            try:
                from assets.models import AssetModel
                asset_model = AssetModel.objects.get(id=asset_model_id)
                instance.asset_model = asset_model
                print(f"Serializer: Set asset_model to {asset_model.name} (ID: {asset_model.id})")
            except AssetModel.DoesNotExist:
                print(f"Serializer: AssetModel {asset_model_id} not found")
        
        # Handle assigned_to - allow clearing (setting to None)
        if 'assigned_to' in validated_data:
            if validated_data['assigned_to'] is None:
                instance.assigned_to = None
                print(f"Serializer: Cleared assigned_to")
            else:
                try:
                    from employees.models import Employee
                    employee = Employee.objects.get(id=validated_data['assigned_to'])
                    instance.assigned_to = employee
                    print(f"Serializer: Set assigned_to to {employee.first_name} {employee.last_name} (ID: {employee.id})")
                except Employee.DoesNotExist:
                    print(f"Serializer: Employee {validated_data['assigned_to']} not found")
        
        # Handle business_unit - allow clearing (setting to None)
        if 'business_unit' in validated_data:
            if validated_data['business_unit'] is None:
                instance.business_unit = None
                print(f"Serializer: Cleared business_unit")
            else:
                try:
                    from business_units.models import BusinessUnit
                    business_unit = BusinessUnit.objects.get(id=validated_data['business_unit'])
                    instance.business_unit = business_unit
                    print(f"Serializer: Set business_unit to {business_unit.name} (ID: {business_unit.id})")
                except BusinessUnit.DoesNotExist:
                    print(f"Serializer: BusinessUnit {validated_data['business_unit']} not found")
        
        # Handle manufacturer - allow clearing (setting to None)
        if 'manufacturer' in validated_data:
            if validated_data['manufacturer'] is None:
                instance.manufacturer = None
                print(f"Serializer: Cleared manufacturer")
            else:
                try:
                    from manufacturers.models import Manufacturer
                    manufacturer = Manufacturer.objects.get(id=validated_data['manufacturer'])
                    instance.manufacturer = manufacturer
                    print(f"Serializer: Set manufacturer to {manufacturer.name} (ID: {manufacturer.id})")
                except Manufacturer.DoesNotExist:
                    print(f"Serializer: Manufacturer {validated_data['manufacturer']} not found")
        
        # Handle device_quality - allow clearing (setting to None)
        if 'device_quality' in validated_data:
            if validated_data['device_quality'] is None:
                instance.device_quality = None
                print(f"Serializer: Cleared device_quality")
            else:
                try:
                    from manufacturers.models import DeviceQuality
                    device_quality = DeviceQuality.objects.get(id=validated_data['device_quality'])
                    instance.device_quality = device_quality
                    print(f"Serializer: Set device_quality to {device_quality.label} (ID: {device_quality.id})")
                except DeviceQuality.DoesNotExist:
                    print(f"Serializer: DeviceQuality {validated_data['device_quality']} not found")
        
        instance.save()
        return instance
        
    class Meta:
        model = Asset
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},  # ID should not be writable in updates
            'name': {'required': False},  # Allow updates without name
            'asset_tag': {'required': False},  # Allow updates without asset_tag
        }

# Dashboard-specific serializers
class AssetTypeWithCountSerializer(serializers.ModelSerializer):
    asset_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = AssetType
        fields = ['id', 'value', 'label', 'description', 'is_active', 'display_order', 'is_accessory', 'asset_count']

class AssetStatusWithCountSerializer(serializers.ModelSerializer):
    asset_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = AssetStatus
        fields = ['id', 'value', 'label', 'description', 'is_active', 'display_order', 'color', 'is_final_status', 'asset_count']
        
        

class AssetModelWithCountSerializer(serializers.ModelSerializer):
    asset_count = serializers.IntegerField(read_only=True)
    manufacturer_name = serializers.CharField(source='manufacturer.name', read_only=True)

    class Meta:
        model = AssetModel
        fields = [
            'id', 'name', 'manufacturer_id', 'manufacturer_name', 'asset_type', 'model_number',
            'description', 'specifications', 'pricing', 'warranty_duration_months',
            'eol_date', 'support_end_date', 'is_active', 'created_date',
            'updated_date', 'asset_count'
        ]