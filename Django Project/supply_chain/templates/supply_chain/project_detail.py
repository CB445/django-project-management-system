{% extends "base.html" %}
{% block title %}{{ project.title }} | Blue Town Council{% endblock %}
{% block content %}

<div style="max-width: 900px; margin: 0 auto; padding: 0 20px;">
  <div class="info-box">
    <h1 style="color: #1e3c72; margin-top: 0;">{{ project.title }}</h1>

    <!-- Status Badge -->
    <div style="margin-bottom: 20px;">
      <span style="background: {% if project.status == 'completed' %}#d4edda{% elif project.status == 'in_progress' %}#cce5ff{% elif project.status == 'on_hold' %}#fff3cd{% else %}#f8d7da{% endif %}; 
                   color: {% if project.status == 'completed' %}#155724{% elif project.status == 'in_progress' %}#004085{% elif project.status == 'on_hold' %}#856404{% else %}#721c24{% endif %}; 
                   padding: 8px 16px; border-radius: 4px; font-size: 1rem; font-weight: 600;">
        {{ project.get_status_display }}
      </span>
    </div>

    <!-- Description -->
    <div style="margin: 25px 0;">
      <h2 style="color: #333; font-size: 1.3rem;">Project Description</h2>
      <p style="color: #555; line-height: 1.8;">
        {{ project.description|default:"No description provided." }}
      </p>
    </div>

    <!-- Project Details -->
    <div style="background: #f9f9f9; padding: 20px; border-radius: 5px; margin: 25px 0;">
      <h2 style="color: #333; font-size: 1.3rem; margin-top: 0;">Project Details</h2>
      
      {% if project.ward %}
        <p style="margin: 10px 0;"><strong>Ward:</strong> {{ project.ward.name }}</p>
      {% endif %}
      
      {% if project.councillor %}
        <p style="margin: 10px 0;"><strong>Councillor in Charge:</strong> {{ project.councillor.name }}</p>
      {% endif %}
      
      {% if project.budget %}
        <p style="margin: 10px 0;"><strong>Budget:</strong> £{{ project.budget|floatformat:2 }}</p>
      {% endif %}
      
      {% if project.start_date %}
        <p style="margin: 10px 0;"><strong>Start Date:</strong> {{ project.start_date|date:"M d, Y" }}</p>
      {% endif %}
      
      {% if project.end_date %}
        <p style="margin: 10px 0;"><strong>End Date:</strong> {{ project.end_date|date:"M d, Y" }}</p>
      {% endif %}
      
      <p style="margin: 10px 0;"><strong>Created:</strong> {{ project.created_at|date:"M d, Y" }}</p>
    </div>

    <!-- Back Button -->
    <div style="margin-top: 30px;">
      <a href="/page2/" style="display: inline-block; padding: 10px 20px; background: #1e3c72; color: white; text-decoration: none; border-radius: 5px;">
        ← Back to All Projects
      </a>
    </div>
  </div>
</div>

{% endblock %}