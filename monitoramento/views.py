from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.db.models import Q
from .models import Medicao
from .forms import MedicaoForm  # Criaremos abaixo
import csv
from django.http import HttpResponse
from io import StringIO
from django.utils import timezone
from datetime import timedelta

def dashboard(request):
    filtro = request.GET.get('filtro', 'hoje')

    if filtro == 'hoje':
        medicoes = Medicao.objects.filter(
            data_hora__date=timezone.now().date()
        ).order_by('-data_hora')[:15]

    elif filtro == 'semana':
        medicoes = Medicao.objects.filter(
            data_hora__gte=timezone.now() - timedelta(days=7)
        ).order_by('-data_hora')[:15]

    elif filtro == 'mes':
        medicoes = Medicao.objects.filter(
            data_hora__gte=timezone.now() - timedelta(days=30)
        ).order_by('-data_hora')[:15]

    else:
        medicoes = Medicao.objects.all().order_by('-data_hora')[:15]

    form = MedicaoForm()
    return render(request, 'monitoramento/dashboard.html', {
        'medicoes': medicoes,
        'form': form,
        'filtro': filtro
    })


def historico(request):
    filtro = request.GET.get('filtro', 'tudo')
    qs = Medicao.objects.all().order_by('-data_hora')

    if filtro == 'hoje':
        qs = qs.filter(data_hora__date=timezone.now().date())
    elif filtro == 'semana':
        qs = qs.filter(data_hora__gte=timezone.now() - timedelta(days=7))
    elif filtro == 'mes':
        qs = qs.filter(data_hora__gte=timezone.now() - timedelta(days=30))

    medicoes = qs[:50]  # Paginação simples
    return render(request, 'monitoramento/historico.html', {'medicoes': medicoes, 'filtro': filtro})

def adicionar_medicao(request):
    if request.method == 'POST':
        form = MedicaoForm(request.POST)
        if form.is_valid():
            medicao = form.save()
            nivel = medicao.get_nivel_alerta()
            if medicao.tem_algum_alerta():
                messages.warning(request, f'Alerta {nivel.upper()}: {"Glicemia" if medicao.tem_alerta_glicemia() else ""} {"Pressão" if medicao.tem_alerta_pressao() else ""} {"Batimentos" if medicao.tem_alerta_batimentos() else ""} {"Saturação" if medicao.tem_alerta_saturacao() else ""}! Verifique.')
            messages.success(request, 'Medição adicionada com sucesso!')
            return redirect('dashboard')
    else:
        form = MedicaoForm()
    return render(request, 'monitoramento/dashboard.html', {'form': form})

def editar_medicao(request, pk):
    medicao = get_object_or_404(Medicao, pk=pk)

    if request.method == 'POST':
        form = MedicaoForm(request.POST, instance=medicao)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True})
        return JsonResponse({'success': False, 'errors': form.errors}, status=400)

    form = MedicaoForm(instance=medicao)
    return render(request, 'monitoramento/partials/form_medicao.html', {
        'form': form
    })

def excluir_medicao(request, pk):
    medicao = get_object_or_404(Medicao, pk=pk)
    medicao.delete()
    messages.success(request, 'Medição excluída!')
    return redirect('dashboard')

def exportar_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="medicoes_saude.csv"'
    writer = csv.writer(response)
    writer.writerow(['Data/Hora', 'Turno', 'Pressão Sistólica', 'Pressão Diastólica', 'Glicemia', 'Batimentos', 'Saturação', 'Observação'])
    for m in Medicao.objects.all().order_by('-data_hora'):
        writer.writerow([
            m.data_hora.strftime('%d/%m/%Y %H:%M'),
            m.get_turno_display(),
            m.pressao_sistolica,
            m.pressao_diastolica,
            m.glicemia,
            m.batimentos,
            m.saturacao,
            m.observacao
        ])
    return response