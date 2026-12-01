import re

from django import forms

from .models import Cliente


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        exclude = ["criado_em"]
        widgets = {
            "tecnicos": forms.CheckboxSelectMultiple(),
            "observacoes": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_cpf_cnpj(self):
        valor = re.sub(r"\D", "", self.cleaned_data["cpf_cnpj"])
        tipo = self.cleaned_data.get("tipo_pessoa")
        esperado = 11 if tipo == "F" else 14
        if len(valor) != esperado:
            raise forms.ValidationError(
                "CPF deve ter 11 dígitos." if tipo == "F" else "CNPJ deve ter 14 dígitos."
            )
        return valor

    def clean_uf(self):
        return self.cleaned_data["uf"].upper()
