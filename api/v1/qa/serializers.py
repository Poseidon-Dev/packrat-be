from rest_framework import serializers
from qa.models import QATemplate, QAChecklistItem, QAInstance, QAResult

class QAChecklistItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = QAChecklistItem
        fields = '__all__'

class QATemplateSerializer(serializers.ModelSerializer):
    checklist_items = QAChecklistItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = QATemplate
        fields = '__all__'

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
