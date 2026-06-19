from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q, Count, Sum
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import logout
from supply_chain.models import NewsItem, CouncilProject, Ward
from .forms import CouncilProjectForm


def is_staff(user):
    """Check if user is staff"""
    return user.is_staff


def home(request):
    """
    Home page view - displays news feed and featured projects
    """
    news_items = NewsItem.objects.all()[:5]
    featured_projects = CouncilProject.objects.filter(status="in_progress")[:3]
    
    context = {
        "news_items": news_items,
        "featured_projects": featured_projects,
    }
    
    return render(request, "home.html", context)


def page1(request):
    """
    Submit Project page - handles project submission form
    """
    if request.method == "POST":
        form = CouncilProjectForm(request.POST)
        if form.is_valid():
            form.save()
            from django.contrib import messages
            messages.success(request, "Your project has been submitted for review.")
            return redirect("page1")
    else:
        form = CouncilProjectForm()
    
    recent_projects = CouncilProject.objects.all()[:5]
    
    context = {
        "form": form,
        "recent_projects": recent_projects,
    }
    
    return render(request, "page1.html", context)


def page2(request):
    """
    View Projects page - displays all council projects with filters
    """
    projects = CouncilProject.objects.all()
    
    # Filter by status
    status_filter = request.GET.get('status', '')
    if status_filter:
        projects = projects.filter(status=status_filter)
    
    # Filter by ward
    ward_filter = request.GET.get('ward', '')
    if ward_filter:
        projects = projects.filter(ward_id=ward_filter)
    
    # Search by title or description
    search_query = request.GET.get('q', '')
    if search_query:
        projects = projects.filter(
            Q(title__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(projects, 10)  # 10 projects per page
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    # Get all wards for the filter dropdown
    wards = Ward.objects.all()
    
    context = {
        "projects": page_obj,
        "wards": wards,
        "page_obj": page_obj,
        "is_paginated": page_obj.has_other_pages(),
    }
    
    return render(request, "page2.html", context)


def project_detail(request, slug):
    """
    Project detail page - displays full details of a single project
    """
    project = get_object_or_404(CouncilProject, slug=slug)
    
    context = {"project": project}
    
    return render(request, "project_detail.html", context)


def staff_login(request):
    """
    Custom login page for staff dashboard access
    """
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('dashboard')
    
    from django.contrib.auth import authenticate, login
    
    error_message = None
    
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard')
        else:
            error_message = "Invalid credentials or you don't have staff access."
    
    context = {"error_message": error_message}
    return render(request, "staff_login.html", context)


def staff_logout(request):
    """
    Custom logout view that redirects to login page
    """
    logout(request)
    return redirect('staff_login')


@login_required(login_url='/staff-login/')
@user_passes_test(is_staff, login_url='/staff-login/')
def dashboard(request):
    """
    Dashboard page - displays project statistics and analytics
    Only accessible to staff members
    """
    # Statistics
    total_projects = CouncilProject.objects.count()
    active_projects = CouncilProject.objects.filter(status='in_progress').count()
    planned_projects = CouncilProject.objects.filter(status='planning').count()
    completed_projects = CouncilProject.objects.filter(status='completed').count()
    
    # Projects by ward with budget sum
    projects_by_ward = CouncilProject.objects.values('ward__name').annotate(
        count=Count('id'),
        total_budget=Sum('budget')
    ).order_by('-count')
    
    # Recently updated projects
    recent_projects = CouncilProject.objects.all().order_by('-created_at')[:5]
    
    context = {
        "total_projects": total_projects,
        "active_projects": active_projects,
        "planned_projects": planned_projects,
        "completed_projects": completed_projects,
        "projects_by_ward": projects_by_ward,
        "recent_projects": recent_projects,
    }
    
    return render(request, "dashboard.html", context)


def page3(request):
    """
    Contact page - displays contact form
    """
    success_message = None
    
    if request.method == "POST":
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()
        
        # Basic validation
        if name and email and subject and message:
            # Here you would normally send an email or save to database
            # For now, we'll just show a success message
            success_message = f"Thank you, {name}! Your message has been received. We'll respond to {email} shortly."
        else:
            success_message = "Please fill in all fields."
    
    context = {
        "success_message": success_message,
    }
    
    return render(request, "page3.html", context)


