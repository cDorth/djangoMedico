from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from .models import Especialidade, Medico
from .forms import EspecialidadeForm, MedicoForm


# ---------- ESPECIALIDADE ----------

@login_required
def especialidade_list(request):
    especialidades = Especialidade.objects.all()
    return render(request, 'medico/especialidade_list.html', {'especialidades': especialidades})


@permission_required('medico.add_especialidade', raise_exception=True)
def especialidade_create(request):
    if request.method == "POST":
        form = EspecialidadeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('especialidade_list')
    else:
        form = EspecialidadeForm()
    return render(request, 'medico/especialidade_form.html', {'form': form})


@permission_required('medico.change_especialidade', raise_exception=True)
def especialidade_update(request, pk):
    especialidade = get_object_or_404(Especialidade, pk=pk)
    if request.method == "POST":
        form = EspecialidadeForm(request.POST, instance=especialidade)
        if form.is_valid():
            form.save()
            return redirect('especialidade_list')
    else:
        form = EspecialidadeForm(instance=especialidade)
    return render(request, 'medico/especialidade_form.html', {'form': form})


@permission_required('medico.delete_especialidade', raise_exception=True)
def especialidade_delete(request, pk):
    especialidade = get_object_or_404(Especialidade, pk=pk)
    if request.method == "POST":
        especialidade.delete()
        return redirect('especialidade_list')
    return render(request, 'medico/confirm_delete.html', {'object': especialidade, 'tipo': 'Especialidade'})


# ---------- MÉDICO ----------

@login_required
def medico_list(request):
    medicos = Medico.objects.all()
    return render(request, 'medico/medico_list.html', {'medicos': medicos})


@permission_required('medico.add_medico', raise_exception=True)
def medico_create(request):
    if request.method == "POST":
        form = MedicoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('medico_list')
    else:
        form = MedicoForm()
    return render(request, 'medico/medico_form.html', {'form': form})


@permission_required('medico.change_medico', raise_exception=True)
def medico_update(request, pk):
    medico = get_object_or_404(Medico, pk=pk)
    if request.method == "POST":
        form = MedicoForm(request.POST, instance=medico)
        if form.is_valid():
            form.save()
            return redirect('medico_list')
    else:
        form = MedicoForm(instance=medico)
    return render(request, 'medico/medico_form.html', {'form': form})


@permission_required('medico.delete_medico', raise_exception=True)
def medico_delete(request, pk):
    medico = get_object_or_404(Medico, pk=pk)
    if request.method == "POST":
        medico.delete()
        return redirect('medico_list')
    return render(request, 'medico/confirm_delete.html', {'object': medico, 'tipo': 'Médico'})
