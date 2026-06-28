{% extends "base.html" %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-md-8">
        <div class="card shadow-sm">
            <div class="card-header bg-white">
                <h4 class="mb-0">{{ 'Редактировать' if service else 'Добавить услугу' }}</h4>
            </div>
            <div class="card-body">
                <form method="POST">
                    <div class="mb-3">
                        <label for="name" class="form-label">Название услуги *</label>
                        <input type="text" class="form-control" id="name" name="name" value="{{ service.name if service else '' }}" required>
                        <small class="text-muted">Минимум 2 символа</small>
                    </div>
                    
                    <div class="mb-3">
                        <label for="description" class="form-label">Описание</label>
                        <textarea class="form-control" id="description" name="description" rows="3">{{ service.description if service else '' }}</textarea>
                    </div>
                    
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label for="price" class="form-label">Цена (₽) *</label>
                            <input type="number" step="0.01" class="form-control" id="price" name="price" value="{{ service.price if service else '' }}" required>
                            <small class="text-muted">Должна быть больше 0</small>
                        </div>
                        
                        <div class="col-md-6 mb-3">
                            <label for="duration" class="form-label">Длительность (мин) *</label>
                            <input type="number" class="form-control" id="duration" name="duration" value="{{ service.duration if service else 60 }}" required>
                            <small class="text-muted">Минимум 15 минут</small>
                        </div>
                    </div>
                    
                    <div class="mb-3">
                        <label for="category" class="form-label">Категория</label>
                        <select class="form-control" id="category" name="category">
                            <option value="">Выберите категорию</option>
                            <option value="Парикмахерские услуги" {% if service and service.category == 'Парикмахерские услуги' %}selected{% endif %}>Парикмахерские услуги</option>
                            <option value="Окрашивание" {% if service and service.category == 'Окрашивание' %}selected{% endif %}>Окрашивание</option>
                            <option value="Ногтевой сервис" {% if service and service.category == 'Ногтевой сервис' %}selected{% endif %}>Ногтевой сервис</option>
                            <option value="Косметология" {% if service and service.category == 'Косметология' %}selected{% endif %}>Косметология</option>
                        </select>
                    </div>
                    
                    <div class="d-flex justify-content-between">
                        <a href="{{ url_for('services') }}" class="btn btn-secondary">Отмена</a>
                        <button type="submit" class="btn btn-danger">Сохранить</button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}