from django.db import migrations, models


def copiar_tecnico(apps, schema_editor):
    Cliente = apps.get_model("ptmservicos", "Cliente")
    for cliente in Cliente.objects.exclude(tecnico__isnull=True):
        cliente.tecnicos.add(cliente.tecnico_id)


def restaurar_tecnico(apps, schema_editor):
    Cliente = apps.get_model("ptmservicos", "Cliente")
    for cliente in Cliente.objects.all():
        primeiro = cliente.tecnicos.first()
        if primeiro:
            cliente.tecnico_id = primeiro.pk
            cliente.save(update_fields=["tecnico"])


class Migration(migrations.Migration):

    dependencies = [
        ("pontoele", "0007_alter_servidor_table"),
        ("ptmservicos", "0002_cliente_tecnico"),
    ]

    operations = [
        migrations.AddField(
            model_name="cliente",
            name="tecnicos",
            field=models.ManyToManyField(blank=True, related_name="+", to="pontoele.servidor", verbose_name="Técnicos responsáveis"),
        ),
        migrations.RunPython(copiar_tecnico, restaurar_tecnico),
        migrations.RemoveField(model_name="cliente", name="tecnico"),
        migrations.AlterField(
            model_name="cliente",
            name="tecnicos",
            field=models.ManyToManyField(blank=True, related_name="clientes_responsavel", to="pontoele.servidor", verbose_name="Técnicos responsáveis"),
        ),
    ]
