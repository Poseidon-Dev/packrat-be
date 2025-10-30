from rest_framework import serializers
from qa.models import QATemplate, QAChecklistItem, QAInstance, QAResult
from assets.models import AssetType
import uuid

class QAChecklistItemSerializer(serializers.ModelSerializer):
    id = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model = QAChecklistItem
        fields = '__all__'

    def create(self, validated_data):
        if not validated_data.get('id'):
            validated_data['id'] = f"qaci-{uuid.uuid4().hex[:12]}"
        return super().create(validated_data)

class QATemplateSerializer(serializers.ModelSerializer):
    id = serializers.CharField(required=False, allow_blank=True)
    checklist_items = QAChecklistItemSerializer(many=True, read_only=True)
    asset_types = serializers.PrimaryKeyRelatedField(
        many=True, queryset=AssetType.objects.all()
    )
    asset_type_names = serializers.SerializerMethodField()
    asset_type_values = serializers.SerializerMethodField()

    def get_asset_type_names(self, obj):
        return [t.label for t in obj.asset_types.all()]

    def get_asset_type_values(self, obj):
        return [t.value for t in obj.asset_types.all()]

    class Meta:
        model = QATemplate
        fields = '__all__'

    def create(self, validated_data):
        asset_types = validated_data.pop('asset_types', [])
        # Ensure id exists (model uses CharField PK without default)
        if not validated_data.get('id'):
            validated_data['id'] = f"qa-{uuid.uuid4().hex[:12]}"
        instance = super().create(validated_data)
        if asset_types:
            instance.asset_types.set(asset_types)
        return instance

    def update(self, instance, validated_data):
        asset_types = validated_data.pop('asset_types', None)
        instance = super().update(instance, validated_data)
        if asset_types is not None:
            instance.asset_types.set(asset_types)
        return instance

class QAResultSerializer(serializers.ModelSerializer):
    checklist_item_name = serializers.CharField(source='checklist_item.item_name', read_only=True)
    tested_by_name = serializers.CharField(source='tested_by.first_name', read_only=True)
    tested_by_last_name = serializers.CharField(source='tested_by.last_name', read_only=True)
    
    class Meta:
        model = QAResult
        fields = '__all__'

class QAInstanceSerializer(serializers.ModelSerializer):
    asset_name = serializers.CharField(source='asset.name', read_only=True)
    asset_tag = serializers.CharField(source='asset.asset_tag', read_only=True)
    qa_template_name = serializers.CharField(source='qa_template.name', read_only=True)
    qa_tested_by_name = serializers.CharField(source='qa_tested_by.first_name', read_only=True)
    qa_tested_by_last_name = serializers.CharField(source='qa_tested_by.last_name', read_only=True)
    results = QAResultSerializer(many=True, read_only=True)
    
    class Meta:
        model = QAInstance
        fields = '__all__'
