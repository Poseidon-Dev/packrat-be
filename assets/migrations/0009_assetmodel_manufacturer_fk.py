from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('manufacturers', '0001_initial'),
        ('assets', '0008_add_new_asset_statuses'),
    ]

    operations = [
        migrations.RenameField(
            model_name='assetmodel',
            old_name='manufacturer_id',
            new_name='manufacturer',
        ),
        migrations.AlterField(
            model_name='assetmodel',
            name='manufacturer',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='asset_models', to='manufacturers.manufacturer'),
        ),
    ]


