import os
import json
import logging
import requests
import qrcode
import base64
from io import BytesIO
from flask import current_app
from typing import Dict, Any, Optional
from dataclasses import dataclass

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class IronPaymentData:
    """Dados necessários para pagamento Iron Pay"""
    name: str
    email: str
    cpf: str
    phone: str
    amount: float
    description: str
    street_name: str = "Não informado"
    number: str = "s/n"
    city: str = "São Paulo"
    state: str = "SP"
    zip_code: str = "01000000"

@dataclass
class IronPaymentResponse:
    """Resposta da Iron Pay API"""
    transaction_hash: str
    pix_code: str
    pix_qr_code: str
    status: str
    amount: float

class IronPayAPI:
    """Cliente para Iron Pay API"""
    
    def __init__(self, api_token: Optional[str] = None, timeout: int = 30, max_retries: int = 3):
        """
        Inicializar Iron Pay API
        
        Args:
            api_token: Token da Iron Pay API (se None, busca em variável de ambiente)
            timeout: Timeout para requisições em segundos
            max_retries: Número máximo de tentativas em caso de falha
        """
        self.API_URL = "https://api.ironpayapp.com.br"
        self.timeout = timeout
        self.max_retries = max_retries
        
        # Configurar token API
        self.api_token = api_token or os.getenv("IRONPAY_API_TOKEN")
        if not self.api_token:
            raise ValueError("IRONPAY_API_TOKEN é obrigatório para usar a Iron Pay API")
        
        # Configurar session para reutilização de conexões
        self.session = requests.Session()
        
        current_app.logger.info(f"✅ Iron Pay API initialized - URL: {self.API_URL}")
        
    def create_pix_payment(self, data: IronPaymentData) -> IronPaymentResponse:
        """
        Criar pagamento PIX via Iron Pay
        
        Args:
            data: Dados do pagamento
            
        Returns:
            IronPaymentResponse: Resposta com dados do PIX
            
        Raises:
            ValueError: Se dados inválidos
            Exception: Se erro na API
        """
        # Validar e limpar dados
        cpf_clean = ''.join(filter(str.isdigit, data.cpf))
        if len(cpf_clean) != 11:
            raise ValueError(f"CPF inválido: {data.cpf}")
            
        phone_clean = ''.join(filter(str.isdigit, data.phone))
        if len(phone_clean) < 10:
            # Se não tem telefone válido, usar padrão
            phone_clean = "11999999999"
            
        amount_cents = int(data.amount * 100)  # Iron Pay usa centavos
        
        # Iron Pay: usar hashes específicos fornecidos pelo usuário
        product_hash = "x6tm5numsa"  # Hash do produto fornecido
        offer_hash = "fmxacoizx9"    # Hash da oferta fornecido
        
        # Preparar payload conforme documentação Iron Pay
        payment_data = {
            "amount": amount_cents,
            "offer_hash": offer_hash,
            "payment_method": "pix",
            "customer": {
                "name": data.name.strip(),
                "email": data.email.strip(),
                "phone_number": phone_clean,
                "document": cpf_clean,
                "street_name": data.street_name,
                "number": data.number,
                "neighborhood": "Centro",
                "city": data.city,
                "state": data.state,
                "zip_code": data.zip_code
            },
            "cart": [{
                "product_hash": product_hash,
                "title": data.description,
                "cover": None,
                "price": amount_cents,
                "quantity": 1,
                "operation_type": 1,
                "tangible": False,
                "product_id": 6561,  # ID fixo conforme documentação
                "offer_id": 9535     # ID fixo conforme documentação
            }],
            "installments": 1,
            "expire_in_days": 1,
            "transaction_origin": "api",
            "tracking": {
                "src": "",
                "utm_source": "",
                "utm_medium": "",
                "utm_campaign": "",
                "utm_term": "",
                "utm_content": ""
            }
        }
        
        current_app.logger.info(f"🔄 Criando PIX Iron Pay - Valor: R${data.amount:.2f}, Cliente: {data.name}")
        
        try:
            # Fazer requisição para Iron Pay API real
            response = self.session.post(
                f"{self.API_URL}/api/public/v1/transactions",
                params={"api_token": self.api_token},
                json=payment_data,
                timeout=self.timeout,
                headers={"Accept": "application/json"}
            )
            
            current_app.logger.info(f"📡 Iron Pay Response: HTTP {response.status_code}")
            current_app.logger.info(f"📡 Iron Pay Response Body: {response.text[:500]}...")
            
            if response.status_code in [200, 201]:
                response_data = response.json()
                current_app.logger.info(f"✅ Iron Pay Success: {response_data}")
                
                # Extrair dados da resposta conforme documentação Iron Pay
                transaction_hash = response_data.get("hash")
                pix_data = response_data.get("pix", {})
                pix_code = pix_data.get("pix_qr_code", "")
                pix_qr_code = pix_data.get("pix_qr_code", "")
                
                if not transaction_hash:
                    raise Exception("Iron Pay não retornou hash da transação")
                
                # Se não tem QR code na resposta, gerar a partir do PIX code
                if pix_code and not pix_qr_code:
                    pix_qr_code = self._generate_qr_code_base64(pix_code)
                
                return IronPaymentResponse(
                    transaction_hash=transaction_hash,
                    pix_code=pix_code or "",
                    pix_qr_code=pix_qr_code or "",
                    status=response_data.get("status", "pending"),
                    amount=data.amount
                )
            else:
                error_msg = f"Iron Pay API error: HTTP {response.status_code}"
                try:
                    error_data = response.json()
                    error_msg += f" - {error_data}"
                except:
                    error_msg += f" - {response.text}"
                
                current_app.logger.error(f"❌ {error_msg}")
                raise Exception(error_msg)
                
        except requests.exceptions.RequestException as e:
            current_app.logger.error(f"❌ Iron Pay connection error: {e}")
            raise Exception(f"Iron Pay connection error: {e}")
        except Exception as e:
            current_app.logger.error(f"❌ Iron Pay error: {e}")
            raise
            
    def check_payment_status(self, transaction_hash: str) -> Dict[str, Any]:
        """
        Verificar status do pagamento
        
        Args:
            transaction_hash: Hash da transação
            
        Returns:
            Dict com status do pagamento
        """
        try:
            response = self.session.get(
                f"{self.API_URL}/api/public/v1/transactions/{transaction_hash}",
                params={"api_token": self.api_token},
                timeout=self.timeout,
                headers={"Accept": "application/json"}
            )
            
            if response.status_code == 200:
                response_data = response.json()
                
                # Mapear status conforme padrão esperado
                status_mapping = {
                    'pending': 'pending',
                    'processing': 'pending',
                    'approved': 'completed',
                    'completed': 'completed',
                    'paid': 'completed',
                    'expired': 'failed',
                    'failed': 'failed',
                    'canceled': 'cancelled',
                    'cancelled': 'cancelled'
                }
                
                current_status = response_data.get('status', 'pending')
                mapped_status = status_mapping.get(current_status.lower(), 'pending')
                
                current_app.logger.info(f"Payment {transaction_hash} status: {current_status} -> {mapped_status}")
                
                # Extrair dados do PIX se disponível
                pix_data = response_data.get("pix", {})
                
                return {
                    'status': mapped_status,
                    'pix_qr_code': pix_data.get("pix_qr_code", ""),
                    'pix_code': pix_data.get("pix_qr_code", "")
                }
            else:
                current_app.logger.error(f"❌ Error checking payment status: HTTP {response.status_code}")
                return {"status": "pending", "message": "Failed to check payment status"}
                
        except Exception as e:
            current_app.logger.error(f"❌ Error checking payment status: {e}")
            return {"status": "pending", "message": str(e)}
    
    def _generate_qr_code_base64(self, pix_code: str) -> str:
        """
        Gerar QR code em base64 a partir do código PIX
        
        Args:
            pix_code: Código PIX
            
        Returns:
            QR code em formato base64
        """
        try:
            import qrcode.constants
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(pix_code)
            qr.make(fit=True)

            img = qr.make_image(fill_color="black", back_color="white")
            buffer = BytesIO()
            img.save(buffer, format='PNG')
            buffer.seek(0)
            
            img_base64 = base64.b64encode(buffer.getvalue()).decode()
            return f"data:image/png;base64,{img_base64}"
            
        except Exception as e:
            current_app.logger.error(f"❌ Error generating QR code: {e}")
            return ""

# Classe para manter compatibilidade com código existente
class IronPaymentAPICompatibility:
    """Wrapper para manter compatibilidade com a interface existente"""
    
    def __init__(self, api_token: Optional[str] = None):
        self.iron_pay = IronPayAPI(api_token)
    
    def create_pix_payment(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Interface compatível com For4Payments para facilitar migração
        
        Args:
            data: Dict com dados do pagamento no formato antigo
            
        Returns:
            Dict com resposta no formato esperado pelo frontend
        """
        # Validar campos obrigatórios
        required_fields = ['name', 'email', 'cpf', 'amount']
        for field in required_fields:
            if field not in data or not data[field]:
                raise ValueError(f"Campo obrigatório ausente: {field}")
        
        # Converter para formato Iron Pay
        payment_data = IronPaymentData(
            name=data['name'],
            email=data['email'],
            cpf=data['cpf'],
            phone=data.get('phone', '11999999999'),
            amount=float(data['amount']),
            description="Taxa de Adesão - Programa Voa Brasil"
        )
        
        # Criar pagamento
        iron_response = self.iron_pay.create_pix_payment(payment_data)
        
        # Retornar no formato esperado (Iron Pay usa hash, não ID)
        return {
            'id': iron_response.transaction_hash,
            'hash': iron_response.transaction_hash,  # Iron Pay usa hash
            'pixCode': iron_response.pix_code,
            'pixQrCode': iron_response.pix_qr_code,
            'expiresAt': None,  # Iron Pay não retorna data de expiração específica
            'status': iron_response.status
        }
    
    def check_payment_status(self, payment_id: str) -> Dict[str, Any]:
        """Verificar status do pagamento mantendo interface compatível"""
        return self.iron_pay.check_payment_status(payment_id)

def create_payment_api(api_token: Optional[str] = None) -> IronPaymentAPICompatibility:
    """
    Factory function para criar instância da Iron Pay API com compatibilidade
    
    Args:
        api_token: Token da API Iron Pay (opcional, usa variável de ambiente se não fornecido)
        
    Returns:
        IronPaymentAPICompatibility: Instância configurada da API
    """
    if api_token is None:
        api_token = os.environ.get("IRONPAY_API_TOKEN")
    
    return IronPaymentAPICompatibility(api_token)

# Para manter compatibilidade direta
def create_iron_pay_provider(api_token: Optional[str] = None) -> IronPayAPI:
    """
    Factory function para criar instância direta da Iron Pay API
    
    Args:
        api_token: Token da API (opcional, usa variável de ambiente se não fornecido)
        
    Returns:
        IronPayAPI: Instância configurada da API
    """
    return IronPayAPI(api_token=api_token)