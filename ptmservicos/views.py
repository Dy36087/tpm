from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from principal.access import administrador_required, usuario_administrador

from .forms import ClienteForm
from .models import Cliente

# Create your views here.

def servicosptm(request):
    return render(request, 'ptmservicos.html', {
        'pode_cadastrar': request.user.is_authenticated and usuario_administrador(request.user),
    })


def osprincipal(request):
    return render(request, 'ptmosprincipal.html')


@administrador_required
def cadastrosprincipal(request):
    return render(request, 'ptmservicoscadastros.html')


@administrador_required
def cadcliente(request):
    form = ClienteForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Cliente cadastrado com sucesso.')
        return redirect('servicoscadcliente')
    return render(request, 'ptmservicoscadcliente.html', {'form': form})


@administrador_required
def conscliente(request):
    q = request.GET.get('q', '').strip()
    clientes = Cliente.objects.all()
    if q:
        digitos = ''.join(ch for ch in q if ch.isdigit())
        filtro = (
            Q(nome__icontains=q)
            | Q(nome_fantasia__icontains=q)
            | Q(telefone__icontains=q)
            | Q(email__icontains=q)
        )
        if digitos:
            filtro |= Q(cpf_cnpj__icontains=digitos)
        clientes = clientes.filter(filtro)
    return render(request, 'ptmservicosconscliente.html', {'clientes': clientes, 'q': q})


@administrador_required
def editcliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    form = ClienteForm(request.POST or None, instance=cliente)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Cliente alterado com sucesso.')
        return redirect('servicosconscliente')
    return render(request, 'ptmservicoscadcliente.html', {'form': form, 'cliente': cliente})


@require_POST
@administrador_required
def excluircliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    cliente.delete()
    messages.success(request, 'Cliente excluído com sucesso.')
    return redirect('servicosconscliente')

