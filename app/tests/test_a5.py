from app.auth import security
from app.utils.product import Product
from app.utils.cart import Cart


# UNIDADE 1: auth/security.py
# CRITÉRIO: Particionamento em Classes de Equivalência
# JUSTIFICATIVA: Dividimos o domínio em senhas 'Válidas' (match) e 'Inválidas' (no-match).

def test_verify_password_equivalencia():
    senha_plana = "minhasenha123"
    senha_hash = security.get_password_hash(senha_plana)
    assert security.verify_password(senha_plana, senha_hash) is True
    assert security.verify_password("senhaerrada", senha_hash) is False


# UNIDADE 2: utils/product.py
# CRITÉRIO: Particionamento em Classes de Equivalência
# JUSTIFICATIVA: Validamos a criação correta do objeto (estado válido) e sua conversão.

def test_product_creation_equivalencia():
    # Dados de entrada da classe válida
    code = "123456"
    name = "Bolacha"
    nutriments = {"sugar": 10}


    prod = Product(code, name, nutriments)

    assert prod.code == code
    assert prod.name == name
    
    expected_dict = {
        "code": code,
        "name": name,
        "nutriments": nutriments
    }
    assert prod.to_dict() == expected_dict


# UNIDADE 3: utils/cart.py
# CRITÉRIO: Análise de Valor Limite & Tabela de Decisão
# JUSTIFICATIVA: 
# - Valor Limite: Testamos carrinho vazio (0) e transição para 1 item.
# - Tabela de Decisão: Testamos a ação de remover item existente vs inexistente.

def test_cart_logic_mocked(mocker):

    mock_product = Product("111", "Teste 1", {})
    mocker.patch('app.utils.cart.ProductService.fetch_product', return_value=mock_product)

    cart = Cart()

    # CRITÉRIO: Análise de Valor Limite (Limite Inferior: 0) ---
    stats_vazio = cart.list_items()
    assert stats_vazio["total_items"] == 0
    assert len(stats_vazio["products"]) == 0

    # Adicionar 1 item para sair do limite inferior
    cart.add_product("111")
    
    stats_com_item = cart.list_items()
    assert stats_com_item["total_items"] == 1
    assert stats_com_item["products"][0]["code"] == "111"

    # CRITÉRIO: Tabela de Decisão (Remoção) ---
    # Regra 1: Item não existe -> Retorna False, Lista mantém tamanho
    resultado_falha = cart.remove_item("999") 
    assert resultado_falha is False
    assert len(cart.products) == 1 

    # Regra 2: Item existe -> Retorna True, Lista esvazia (volta ao limite 0)
    resultado_sucesso = cart.remove_item("111")
    assert resultado_sucesso is True
    assert len(cart.products) == 0