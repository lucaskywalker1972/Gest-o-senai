from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Equipamento, Manutencao
from .forms import EquipamentoForm, ManutencaoForm

def is_admin(user):
    return user.is_superuser or user.groups.filter(name='Administrador').exists()

@login_required
def dashboard(request):
    equipamentos = Equipamento.objects.all()

    laboratorio = request.GET.get('laboratorio')
    if laboratorio:
        equipamentos = equipamentos.filter(laboratorio_destino__icontains=laboratorio)

    status_filtro = request.GET.get('status')
    if status_filtro:
        equipamentos = equipamentos.filter(status=status_filtro)

    alertas = [eq for eq in Equipamento.objects.all() if eq.alerta_vencimento()]

    return render(request, 'inventario/dashboard.html', {
        'equipamentos': equipamentos,
        'alertas': alertas,
        'status_atual': status_filtro,
        'laboratorio_atual': laboratorio
    })

@login_required
def cadastrar_equipamento(request):
    if request.method == 'POST':
        form = EquipamentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = EquipamentoForm()
    return render(request, 'inventario/form_generico.html', {'form': form, 'titulo': 'Cadastrar Equipamento'})

@user_passes_test(is_admin)
def editar_equipamento(request, pk):
    equipamento = get_object_or_404(Equipamento, pk=pk)
    if request.method == 'POST':
        form = EquipamentoForm(request.POST, instance=equipamento)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = EquipamentoForm(instance=equipamento)
    return render(request, 'inventario/form_generico.html', {'form': form, 'titulo': 'Editar Equipamento'}) # Permite edição

@user_passes_test(is_admin)
def excluir_equipamento(request, pk):
    equipamento = get_object_or_404(Equipamento, pk=pk)
    if request.method == 'POST':
        equipamento.delete() # Permite exclusão
        return redirect('dashboard')
    return render(request, 'inventario/confirmar_exclusao.html', {'equipamento': equipamento})

@login_required
def registrar_manutencao(request):
    if request.method == 'POST':
        form = ManutencaoForm(request.POST)
        if form.is_valid():
            manutencao = form.save(commit=False)
            manutencao.tecnico = request.user
            manutencao.save()
            return redirect('dashboard')
    else:
        form = ManutencaoForm()
    return render(request, 'inventario/form_generico.html', {'form': form, 'titulo': 'Registrar Manutenção'})

@login_required
def historico_manutencao(request, pk):
    equipamento = get_object_or_404(Equipamento, pk=pk)
    # Histórico em ordem cronológica (do mais recente pro mais antigo)
    manutencoes = equipamento.manutencoes.all().order_by('-data_realizacao')
    return render(request, 'inventario/historico.html', {'equipamento': equipamento, 'manutencoes': manutencoes})

@login_required
def relatorio_pdf(request):
    # Rota simples desenhada para a impressão nativa do navegador gerando PDF [cite: 93]
    equipamentos = Equipamento.objects.all()
    return render(request, 'inventario/relatorio_impressao.html', {'equipamentos': equipamentos})