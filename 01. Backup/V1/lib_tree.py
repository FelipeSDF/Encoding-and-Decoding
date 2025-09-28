# lib_tree.py

# --- Estrutura da Árvore ---

class Node:
    """Representa um nó na árvore. Simples e sem alterações."""
    def __init__(self, dado):
        self.dado = dado
        self.esquerda = None
        self.direita = None

class BinaryTree:
    """
    Representa a Árvore Binária, construída de forma a preservar a ordem
    da mensagem quando lida em Pós-Ordem.
    """
    def __init__(self):
        self.raiz = None

    def build_from_list(self, data_list: list):
        """Método público para construir a árvore a partir de uma lista de dados."""
        self.raiz = self._build_tree_recursively(data_list)

    def _build_tree_recursively(self, data_list: list):
        """
        O coração do algoritmo: constrói a árvore de forma que o percurso
        em pós-ordem retorne a lista original.
        """
        if not data_list:
            return None

        # 1. O último elemento da lista será a raiz da (sub)árvore atual.
        root_data = data_list[-1]
        node = Node(root_data)
        
        # 2. O resto da lista é dividido para as sub-árvores.
        remaining_data = data_list[:-1]
        mid_point = len(remaining_data) // 2
        
        # 3. Constrói recursivamente as sub-árvores esquerda e direita.
        node.esquerda = self._build_tree_recursively(remaining_data[:mid_point])
        node.direita = self._build_tree_recursively(remaining_data[mid_point:])
        
        return node

    def get_post_order_data(self) -> list:
        """Retorna os dados da árvore em Pós-Ordem."""
        dados = []
        self._post_order_traversal(self.raiz, dados)
        return dados

    def _post_order_traversal(self, node, data_list):
        """Percorre a árvore em Pós-Ordem (Esquerda -> Direita -> Raiz)."""
        if node is None:
            return
        self._post_order_traversal(node.esquerda, data_list)
        self._post_order_traversal(node.direita, data_list)
        data_list.append(node.dado)

# --- Lógica de Criptografia ---

class CryptoManager:
    """Gerencia os processos de encriptação e decriptação."""
    def __init__(self, key: int, delimiter: str = "-"):
        self.key = key
        self.delimiter = delimiter

    def encrypt(self, message: str) -> str:
        # 1. Prepara a mensagem: substitui espaços e a torna maiúscula.
        processed_message = message.upper().replace(' ', '%20%')
        
        # 2. Encripta cada caractere.
        encrypted_chars = [chr(ord(char) + self.key) for char in processed_message]
        
        # 3. Constrói a árvore com os caracteres encriptados.
        tree = BinaryTree()
        tree.build_from_list(encrypted_chars)
        
        # 4. Extrai os dados da árvore em Pós-Ordem (deve ser a mesma lista).
        post_order_chars = tree.get_post_order_data()
        
        # 5. Converte cada caractere para binário.
        binary_list = [bin(ord(char))[2:] for char in post_order_chars]
        
        # 6. Junta tudo em uma string única.
        return self.delimiter.join(binary_list)

    def decrypt(self, encoded_string: str) -> str:
        # 1. Quebra a string única em uma lista de binários.
        binary_list = encoded_string.strip().split(self.delimiter)
        
        # 2. Converte de volta para caracteres encriptados.
        encrypted_chars = [chr(int(b, 2)) for b in binary_list]
        
        # 3. Decripta cada caractere.
        decrypted_chars = [chr(ord(char) - self.key) for char in encrypted_chars]
        
        # 4. Junta e desfaz a substituição do espaço.
        processed_message = "".join(decrypted_chars)
        original_message = processed_message.replace('%20%', ' ')
        
        return original_message