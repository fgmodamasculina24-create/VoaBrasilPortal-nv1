from app import app, db
from flask import render_template, request, redirect, url_for, flash, jsonify, current_app
from models import User, Application
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import re
import requests
import random

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/lista-programas')
def lista_programas():
    return render_template('lista-programas.html')

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        try:
            # Get form data
            full_name = request.form.get('full_name')
            email = request.form.get('email')
            phone = request.form.get('phone')
            cpf = request.form.get('cpf')
            birth_date = request.form.get('birth_date')
            education_level = request.form.get('education_level')
            city = request.form.get('city')
            state = request.form.get('state')
            
            # Validate required fields
            if not all([full_name, email, phone, cpf, birth_date, education_level, city, state]):
                flash('Todos os campos são obrigatórios.', 'error')
                return render_template('cadastro.html')
            
            # Validate email format
            if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
                flash('Email inválido.', 'error')
                return render_template('cadastro.html')
            
            # Check if email already exists
            existing_application = Application.query.filter_by(email=email).first()
            if existing_application:
                flash('Email já cadastrado no sistema.', 'error')
                return render_template('cadastro.html')
            
            # Parse birth date
            try:
                birth_date_obj = datetime.strptime(birth_date, '%Y-%m-%d').date()
            except ValueError:
                flash('Data de nascimento inválida.', 'error')
                return render_template('cadastro.html')
            
            # Create new application
            new_application = Application(
                user_id=1,  # Default user for now
                full_name=full_name,
                email=email,
                phone=phone,
                cpf=cpf,
                birth_date=birth_date_obj,
                education_level=education_level,
                city=city,
                state=state
            )
            
            db.session.add(new_application)
            db.session.commit()
            
            flash('Cadastro realizado com sucesso! Você receberá informações sobre o processo seletivo por email.', 'success')
            return redirect(url_for('index'))
            
        except Exception as e:
            db.session.rollback()
            flash('Erro ao processar cadastro. Tente novamente.', 'error')
            app.logger.error(f"Error in cadastro: {str(e)}")
            return render_template('cadastro.html')
    
    return render_template('cadastro.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/api/consulta-cpf/<cpf>')
def consulta_cpf(cpf):
    """API endpoint for CPF consultation"""
    try:
        # Remove any formatting from CPF
        cpf_clean = re.sub(r'\D', '', cpf)
        
        # Make request to external API
        api_url = f"https://consulta.fontesderenda.blog/cpf.php?token=1285fe4s-e931-4071-a848-3fac8273c55a&cpf={cpf_clean}"
        response = requests.get(api_url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return jsonify(data)
        else:
            return jsonify({"error": "API request failed"}), 500
            
    except requests.RequestException as e:
        return jsonify({"error": "Connection error"}), 500
    except Exception as e:
        return jsonify({"error": "Internal error"}), 500

@app.route('/verificar')
def verificar():
    return render_template('verificar.html')

@app.route('/informacoes')
def informacoes():
    return render_template('informacoes.html')

@app.route('/vagas')
def vagas():
    return render_template('vagas.html')

@app.route('/aprovado')
def aprovado():
    return render_template('aprovado.html')

@app.route('/pagamento')
def pagamento():
    return render_template('pagamento.html')

@app.route('/api/create-pix-payment', methods=['POST'])
def create_pix_payment():
    try:
        from payment_api import create_payment_api
        import json
        
        # Get user data from localStorage (passed in request)
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Dados não fornecidos'}), 400
        
        # Create payment API instance
        payment_api = create_payment_api()
        
        # Payment data
        payment_data = {
            'name': data.get('name'),
            'email': data.get('email'),
            'cpf': data.get('cpf'),
            'phone': data.get('phone', '11999999999'),
            'amount': 78.33  # Taxa de adesão fixa
        }
        
        # Validate required fields
        required_fields = ['name', 'email', 'cpf']
        for field in required_fields:
            if not payment_data.get(field):
                return jsonify({'error': f'Campo obrigatório: {field}'}), 400
        
        # Create PIX payment
        pix_data = payment_api.create_pix_payment(payment_data)
        
        return jsonify({
            'success': True,
            'pixCode': pix_data.get('pixCode'),
            'pixQrCode': pix_data.get('pixQrCode'),
            'paymentId': pix_data.get('hash'),  # Iron Pay usa hash
            'paymentHash': pix_data.get('hash'),  # Campo adicional para compatibilidade
            'expiresAt': pix_data.get('expiresAt')
        })
        
    except Exception as e:
        current_app.logger.error(f"Erro ao criar pagamento PIX: {str(e)}")
        return jsonify({'error': str(e)}), 500



@app.route('/api/share/<platform>')
def share_api(platform):
    """API endpoint for social sharing"""
    url = request.url_root
    title = "Programa Voa Brasil - Governo Federal"
    description = "Programa Nacional de Transporte Aéreo Social do Governo Federal"
    
    share_urls = {
        'facebook': f'https://www.facebook.com/sharer/sharer.php?u={url}',
        'twitter': f'https://twitter.com/intent/tweet?url={url}&text={title}',
        'whatsapp': f'https://wa.me/?text={title} {url}',
        'link': url
    }
    
    return jsonify({'url': share_urls.get(platform, url)})

@app.errorhandler(404)
def page_not_found(error):
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('index.html'), 500
