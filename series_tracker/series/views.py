from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Avg
from .models import Serie, Genre, Plateforme, Progression
from .forms import SerieForm, RechercheForm


def ajouter_donnees():
    genres = [
        "Action",
        "Comédie",
        "Drame",
        "Science-fiction",
        "Thriller",
        "Animation",
        "Aventure",
        "Fantastique"
    ]

    plateformes = [
        "Netflix",
        "Disney+",
        "Prime Video",
        "HBO Max",
        "Apple TV+",
        "Canal+"
    ]

    for g in genres:
        Genre.objects.get_or_create(nom=g)

    for p in plateformes:
        Plateforme.objects.get_or_create(nom=p)


def accueil(request):
    stats = {
        'total_series': Serie.objects.count(),
        'total_saisons': Serie.objects.aggregate(total=Sum('nb_saisons'))['total'] or 0,
        'total_episodes': Serie.objects.aggregate(total=Sum('nb_episodes_total'))['total'] or 0,
        'moyenne_notes': Serie.objects.aggregate(avg=Avg('note'))['avg'] or 0,
    }

    dernieres_series = Serie.objects.all().order_by('-date_ajout')[:6]
    meilleures_series = Serie.objects.filter(note__gte=8).order_by('-note')[:6]

    context = {
        'stats': stats,
        'dernieres_series': dernieres_series,
        'meilleures_series': meilleures_series,
    }

    return render(request, 'series/accueil.html', context)


def serie_list(request):
    series = Serie.objects.all()

    form = RechercheForm(request.GET or None)

    if form.is_valid():
        recherche = form.cleaned_data.get('recherche')
        note_min = form.cleaned_data.get('note_min')
        genre = form.cleaned_data.get('genre')

        if recherche:
            series = series.filter(titre__icontains=recherche)

        if note_min is not None:
            series = series.filter(note__gte=note_min)

        if genre:
            series = series.filter(genre=genre)

    if request.user.is_authenticated:
        for serie in series:
            progression, created = Progression.objects.get_or_create(
                user=request.user,
                serie=serie
            )

            serie.saison_actuelle = progression.saison_actuelle
            serie.episode_actuel = progression.episode_actuel
            serie.progression_pourcentage = progression.progression_pourcentage

    return render(request, 'series/serie_list.html', {
        'series': series,
        'form': form
    })


def serie_detail(request, pk):
    serie = get_object_or_404(Serie, pk=pk)

    progression = None

    if request.user.is_authenticated:
        progression, created = Progression.objects.get_or_create(
            user=request.user,
            serie=serie
        )

    return render(request, 'series/serie_detail.html', {
        'serie': serie,
        'progression': progression
    })


@login_required
def serie_create(request):

    ajouter_donnees()

    if request.method == 'POST':
        form = SerieForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

            messages.success(request, 'Série ajoutée avec succès !')

            return redirect('serie_list')

    else:
        form = SerieForm()

    return render(request, 'series/serie_form.html', {
        'form': form,
        'titre': 'Ajouter une série'
    })


@login_required
def serie_update(request, pk):

    ajouter_donnees()

    serie = get_object_or_404(Serie, pk=pk)

    if request.method == 'POST':
        form = SerieForm(request.POST, request.FILES, instance=serie)

        if form.is_valid():
            form.save()

            messages.success(request, 'Série modifiée avec succès !')

            return redirect('serie_detail', pk=serie.pk)

    else:
        form = SerieForm(instance=serie)

    return render(request, 'series/serie_form.html', {
        'form': form,
        'titre': 'Modifier la série'
    })


@login_required
def serie_delete(request, pk):
    serie = get_object_or_404(Serie, pk=pk)

    if request.method == 'POST':
        serie.delete()

        messages.success(request, 'Série supprimée avec succès !')

        return redirect('serie_list')

    return render(request, 'series/serie_confirm_delete.html', {
        'serie': serie
    })


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            messages.success(request, 'Compte créé avec succès ! Bienvenue.')

            return redirect('serie_list')

    else:
        form = UserCreationForm()

    return render(request, 'series/register.html', {
        'form': form
    })


@login_required
def serie_progression(request, pk):
    serie = get_object_or_404(Serie, pk=pk)

    progression, created = Progression.objects.get_or_create(
        user=request.user,
        serie=serie
    )

    if request.method == 'POST':
        saison = request.POST.get('saison_actuelle')
        episode = request.POST.get('episode_actuel')

        if saison:
            progression.saison_actuelle = int(saison)

        if episode:
            progression.episode_actuel = int(episode)

        progression.save()

        return redirect('serie_detail', pk=serie.pk)

    return render(request, 'series/serie_progression.html', {
        'serie': serie,
        'progression': progression
    })


@login_required
def ma_progression(request):
    progressions = Progression.objects.filter(
        user=request.user
    ).select_related('serie')

    return render(request, 'series/ma_progression.html', {
        'progressions': progressions
    })
