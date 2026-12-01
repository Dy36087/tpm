from django.db import models


class Cliente(models.Model):
    TIPO_PESSOA_CHOICES = [
        ("F", "Pessoa Física"),
        ("J", "Pessoa Jurídica"),
    ]

    tipo_pessoa = models.CharField("Tipo de pessoa", max_length=1, choices=TIPO_PESSOA_CHOICES, default="F")
    nome = models.CharField("Nome / Razão social", max_length=150)
    nome_fantasia = models.CharField("Nome fantasia", max_length=150, blank=True)
    cpf_cnpj = models.CharField("CPF / CNPJ", max_length=18, unique=True)
    rg_ie = models.CharField("RG / Inscrição estadual", max_length=20, blank=True)
    responsavel = models.CharField("Responsável / Contato", max_length=100, blank=True)
    telefone = models.CharField("Telefone", max_length=20, blank=True)
    email = models.EmailField("E-mail", blank=True)
    cep = models.CharField("CEP", max_length=9, blank=True)
    endereco = models.CharField("Endereço", max_length=150, blank=True)
    numero = models.CharField("Número", max_length=10, blank=True)
    complemento = models.CharField("Complemento", max_length=60, blank=True)
    bairro = models.CharField("Bairro", max_length=80, blank=True)
    cidade = models.CharField("Cidade", max_length=80, blank=True)
    uf = models.CharField("UF", max_length=2, blank=True)
    observacoes = models.TextField("Observações", blank=True)
    tecnicos = models.ManyToManyField(
        "pontoele.Servidor",
        verbose_name="Técnicos responsáveis",
        blank=True,
        related_name="clientes_responsavel",
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome
