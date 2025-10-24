from rest_framework import serializers
from returns.models import ReturnTemplate, ReturnChecklistItem, ReturnInstance, ReturnResult

class ReturnChecklistItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReturnChecklistItem
        fields = '__all__'

class ReturnTemplateSerializer(serializers.ModelSerializer):
    checklist_items = ReturnChecklistItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = ReturnTemplate
        fields = '__all__'

class ReturnResultSerializer(serializers.ModelSerializer):
    checklist_item_name = serializers.CharField(source='checklist_item.item_name', read_only=True)
    processed_by_name = serializers.CharField(source='processed_by.first_name', read_only=True)
    processed_by_last_name = serializers.CharField(source='processed_by.last_name', read_only=True)
    
    class Meta:
        model = ReturnResult
        fields = '__all__'

class ReturnInstanceSerializer(serializers.ModelSerializer):
    asset_name = serializers.CharField(source='asset.name', read_only=True)
    asset_tag = serializers.CharField(source='asset.asset_tag', read_only=True)
    return_template_name = serializers.CharField(source='return_template.name', read_only=True)
    returned_by_name = serializers.CharField(source='returned_by.first_name', read_only=True)
    returned_by_last_name = serializers.CharField(source='returned_by.last_name', read_only=True)
    processed_by_name = serializers.CharField(source='processed_by.first_name', read_only=True)
    processed_by_last_name = serializers.CharField(source='processed_by.last_name', read_only=True)
    results = ReturnResultSerializer(many=True, read_only=True)
    
    class Meta:
        model = ReturnInstance
        fields = '__all__'
