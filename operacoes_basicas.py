import streamlit as st
import math

# ============================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================
st.set_page_config(
    page_title="Operações Básicas",
    page_icon="🧮",
    layout="wide"
)

# ============================================
# CSS PERSONALIZADO
# ============================================
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1a1a2e;
        text-align: center;
        margin-bottom: 0.3rem;
    }
    .subtitle {
        font-size: 1.05rem;
        color: #555;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .concept-card {
        background: #f8f9fa;
        border-radius: 12px;
        padding: 1.2rem;
        border-left: 4px solid;
        margin-bottom: 1rem;
    }
    .step-box {
        background: #fff8e1;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        border-left: 4px solid #ffc107;
    }
    .math-board {
        background-color: #2c3e50;
        color: #ecf0f1;
        font-family: 'Courier New', Courier, monospace;
        font-size: 1.5rem;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        width: fit-content;
        margin: 0 auto;
        line-height: 1.5;
        letter-spacing: 2px;
    }
    .param-box {
        background: #fff;
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# FUNÇÕES MATEMÁTICAS AUXILIARES
# ============================================
def calcular_mmc(a, b):
    return abs(a * b) // math.gcd(a, b)

def formatar_conta_armada(num1, num2, operador, resultado, casas_decimais=0):
    """Gera o HTML para a continha armada estilo lousa"""
    if casas_decimais > 0:
        formato = f"{{:.{casas_decimais}f}}"
        n1_str = formato.format(num1).replace('.', ',')
        n2_str = formato.format(num2).replace('.', ',')
        res_str = formato.format(resultado).replace('.', ',')
    else:
        n1_str = str(int(num1))
        n2_str = str(int(num2))
        res_str = str(int(resultado))
    
    tamanho_max = max(len(n1_str), len(n2_str) + 2, len(res_str))
    
    linha1 = n1_str.rjust(tamanho_max)
    linha2 = f"{operador} " + n2_str.rjust(tamanho_max - 2)
    traco = "-" * tamanho_max
    linha3 = res_str.rjust(tamanho_max)
    
    html = f"""
    <div class="math-board">
        {linha1}<br>
        {linha2}<br>
        {traco}<br>
        {linha3}
    </div>
    """
    return html

# ============================================
# TÍTULO E MENU LATERAL
# ============================================
st.markdown('<div class="main-title">🧮 Algoritmos das Operações Básicas</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Aprenda o passo a passo de como estruturar e resolver cálculos matemáticos</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Navegação")
    topico = st.radio(
        "Escolha o Conjunto Numérico:",
        [
            "1. Números Naturais (Inteiros Positivos)", 
            "2. Números Decimais (Com Vírgula)",
            "3. Números Racionais (Frações)"
        ],
        index=0
    )

# ============================================
# TÓPICO 1: NÚMEROS NATURAIS
# ============================================
if topico == "1. Números Naturais (Inteiros Positivos)":
    st.markdown("""
    <div class="concept-card" style="border-left-color: #3498db;">
        <b>Números Naturais (ℕ):</b> São os números que usamos para contar (0, 1, 2, 3...). 
        O segredo das operações aqui é <b>alinhar os números pela direita</b> (unidade com unidade, dezena com dezena).
    </div>
    """, unsafe_allow_html=True)
    
    col_ctrl, col_lousa = st.columns([1, 2])
    
    with col_ctrl:
        st.markdown("<div class='param-box'>", unsafe_allow_html=True)
        st.subheader("Entrada de Dados")
        num1 = st.number_input("Primeiro Número", min_value=0, value=125, step=1)
        operacao = st.selectbox("Operação", ["Adição (+)", "Subtração (-)", "Multiplicação (x)", "Divisão (÷)"])
        num2 = st.number_input("Segundo Número", min_value=0, value=45, step=1)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_lousa:
        st.subheader("📝 Lousa Digital (Algoritmo)")
        
        if operacao == "Adição (+)":
            st.markdown(formatar_conta_armada(num1, num2, "+", num1 + num2), unsafe_allow_html=True)
            st.info("💡 **Regra:** Alinhe pela direita. Se a soma de uma coluna passar de 9, 'vai um' para a próxima coluna à esquerda.")
            
        elif operacao == "Subtração (-)":
            if num1 < num2:
                st.warning(f"⚠️ **Atenção:** Como {num1} é menor que {num2}, o resultado será negativo (-{num2 - num1}). Isso foge do conjunto dos Naturais (entra nos Inteiros).")
            else:
                st.markdown(formatar_conta_armada(num1, num2, "-", num1 - num2), unsafe_allow_html=True)
                st.info("💡 **Regra:** Alinhe pela direita. Se o número de cima for menor que o de baixo, 'pegue emprestado' da coluna à esquerda.")
                
        elif operacao == "Multiplicação (x)":
            st.markdown(formatar_conta_armada(num1, num2, "x", num1 * num2), unsafe_allow_html=True)
            st.info("💡 **Regra:** Multiplique cada algarismo do número de baixo por todos os de cima. Pule uma casa (adicione um 0 ou +) para cada nova linha e some tudo no final.")
            
        elif operacao == "Divisão (÷)":
            if num2 == 0:
                st.error("🚨 Impossível dividir por zero!")
            else:
                quociente = num1 // num2
                resto = num1 % num2
                st.markdown(f"""
                <div class="math-board" style="display:flex; justify-content:center; gap:20px;">
                    <div style="text-align:right;">
                        {num1}<br>
                        -{quociente * num2}<br>
                        ---<br>
                        {resto} (Resto)
                    </div>
                    <div style="border-left: 2px solid white; padding-left: 20px;">
                        {num2}<br>
                        ---<br>
                        {quociente}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                st.info(f"💡 **Regra (Algoritmo de Euclides):** O quociente (resultado inteiro) é **{quociente}** e sobram **{resto}**.")

# ============================================
# TÓPICO 2: NÚMEROS DECIMAIS
# ============================================
elif topico == "2. Números Decimais (Com Vírgula)":
    st.markdown("""
    <div class="concept-card" style="border-left-color: #e74c3c;">
        <b>Números Decimais:</b> Representam pedaços de um inteiro. 
        A regra de ouro para somar e subtrair é: <b>Vírgula embaixo de vírgula!</b> Na multiplicação e divisão, as regras mudam um pouquinho.
    </div>
    """, unsafe_allow_html=True)
    
    col_ctrl, col_lousa = st.columns([1, 2])
    
    with col_ctrl:
        st.markdown("<div class='param-box'>", unsafe_allow_html=True)
        num1 = st.number_input("Primeiro Número (ex: 12.5)", value=12.5, step=0.1)
        operacao = st.selectbox("Operação", ["Adição (+)", "Subtração (-)", "Multiplicação (x)", "Divisão (÷)"])
        num2 = st.number_input("Segundo Número (ex: 3.45)", value=3.45, step=0.1)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_lousa:
        st.subheader("📝 Lousa Digital (Algoritmo)")
        
        # Descobre qual número tem mais casas decimais
        str_n1 = str(float(num1))
        str_n2 = str(float(num2))
        casas_n1 = len(str_n1.split('.')[1]) if '.' in str_n1 else 0
        casas_n2 = len(str_n2.split('.')[1]) if '.' in str_n2 else 0
        max_casas = max(casas_n1, casas_n2)
        
        if operacao in ["Adição (+)", "Subtração (-)"]:
            # Força o mesmo número de casas decimais para alinhar a vírgula
            sinal = "+" if operacao == "Adição (+)" else "-"
            resultado = num1 + num2 if operacao == "Adição (+)" else num1 - num2
            
            st.markdown(formatar_conta_armada(num1, num2, sinal, resultado, casas_decimais=max_casas), unsafe_allow_html=True)
            
            st.info("💡 **Regra de Ouro:** Coloque vírgula embaixo de vírgula. Se precisar, adicione zeros à direita para igualar as casas decimais antes de calcular!")
            
        elif operacao == "Multiplicação (x)":
            resultado = num1 * num2
            total_casas = casas_n1 + casas_n2
            
            st.markdown(f"""
            <div class="math-board" style="text-align: right;">
                {str_n1.replace('.', ',')} <span style="font-size:1rem; color:#f1c40f;">({casas_n1} casas)</span><br>
              x {str_n2.replace('.', ',')} <span style="font-size:1rem; color:#f1c40f;">({casas_n2} casas)</span><br>
              {'-' * 20}<br>
                {f"{resultado:.{total_casas}f}".replace('.', ',')} <span style="font-size:1rem; color:#2ecc71;">(Total: {total_casas} casas)</span>
            </div>
            """, unsafe_allow_html=True)
            
            st.info("💡 **Regra:** Esqueça a vírgula e multiplique normalmente. No final, conte quantas casas decimais havia nos dois números originais juntos, e coloque essa mesma quantidade no resultado.")
            
        elif operacao == "Divisão (÷)":
            if num2 == 0:
                st.error("🚨 Impossível dividir por zero!")
            else:
                resultado = num1 / num2
                multiplicador = 10 ** max_casas
                n1_int = int(num1 * multiplicador)
                n2_int = int(num2 * multiplicador)
                
                st.markdown(f"""
                <div class="step-box" style="font-size:1.1rem; line-height:2;">
                    <b>Passo 1: Igualar as casas decimais</b><br>
                    Temos que andar com a vírgula <b>{max_casas}</b> vezes para a direita em ambos os números para sumir com ela.<br>
                    {num1} &rarr; <b>{n1_int}</b><br>
                    {num2} &rarr; <b>{n2_int}</b>
                    <hr>
                    <b>Passo 2: Dividir os inteiros</b><br>
                    Agora resolvemos <b>{n1_int} ÷ {n2_int}</b> normalmente.<br>
                    Resultado exato = <b style="color:#e74c3c; font-size:1.3rem;">{resultado:.4f}</b> (arredondado)
                </div>
                """, unsafe_allow_html=True)

# ============================================
# TÓPICO 3: NÚMEROS RACIONAIS (FRAÇÕES)
# ============================================
elif topico == "3. Números Racionais (Frações)":
    st.markdown("""
    <div class="concept-card" style="border-left-color: #2ecc71;">
        <b>Frações (Racionais):</b> Um número racional é qualquer número que pode ser escrito como uma razão (fração) entre dois inteiros. 
        Para somar ou subtrair, os denominadores (a parte de baixo) precisam ser iguais!
    </div>
    """, unsafe_allow_html=True)
    
    col_ctrl, col_lousa = st.columns([1, 2.5])
    
    with col_ctrl:
        st.markdown("<div class='param-box'>", unsafe_allow_html=True)
        st.subheader("Fração 1")
        n1 = st.number_input("Numerador 1", value=1, step=1)
        d1 = st.number_input("Denominador 1", min_value=1, value=2, step=1)
        
        st.markdown("---")
        operacao = st.selectbox("Operação", ["Adição (+)", "Subtração (-)", "Multiplicação (x)", "Divisão (÷)"])
        st.markdown("---")
        
        st.subheader("Fração 2")
        n2 = st.number_input("Numerador 2", value=1, step=1)
        d2 = st.number_input("Denominador 2", min_value=1, value=4, step=1)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_lousa:
        st.subheader("📝 Passo a Passo Matemático")
        sinal_tex = {"Adição (+)": "+", "Subtração (-)": "-", "Multiplicação (x)": r"\cdot", "Divisão (÷)": r"\div"}[operacao]
        
        # Expressão Original
        st.markdown("**1. A Expressão Original:**")
        st.markdown(rf"$$ \frac{{{n1}}}{{{d1}}} {sinal_tex} \frac{{{n2}}}{{{d2}}} $$")
        st.markdown("---")
        
        if operacao in ["Adição (+)", "Subtração (-)"]:
            if d1 == d2:
                # Denominadores Iguais
                st.info("💡 **Regra:** Como os denominadores já são iguais, basta conservar a parte de baixo e operar a de cima!")
                res_n = n1 + n2 if operacao == "Adição (+)" else n1 - n2
                res_d = d1
                st.markdown(rf"$$ \frac{{{n1} {sinal_tex} {n2}}}{{{d1}}} = \frac{{{res_n}}}{{{res_d}}} $$")
            else:
                # Denominadores Diferentes (Precisa MMC)
                st.warning("⚠️ **Atenção:** Os denominadores são diferentes. Precisamos encontrar o Mínimo Múltiplo Comum (MMC) para igualá-los.")
                mmc = calcular_mmc(d1, d2)
                
                st.markdown(rf"**2. MMC entre {d1} e {d2} é {mmc}**")
                
                # Frações equivalentes (divide pelo de baixo, multiplica pelo de cima)
                novo_n1 = (mmc // d1) * n1
                novo_n2 = (mmc // d2) * n2
                
                st.markdown("**3. Ajustando as frações (Frações Equivalentes):**")
                st.markdown(rf"$$ \frac{{{n1} \times {(mmc//d1)}}}{{{d1} \times {(mmc//d1)}}} {sinal_tex} \frac{{{n2} \times {(mmc//d2)}}}{{{d2} \times {(mmc//d2)}}} \implies \frac{{{novo_n1}}}{{{mmc}}} {sinal_tex} \frac{{{novo_n2}}}{{{mmc}}} $$")
                
                # Resultado final não simplificado
                res_n = novo_n1 + novo_n2 if operacao == "Adição (+)" else novo_n1 - novo_n2
                res_d = mmc
                st.markdown("**4. Resolvendo:**")
                st.markdown(rf"$$ \frac{{{novo_n1} {sinal_tex} {novo_n2}}}{{{mmc}}} = \mathbf{{\frac{{{res_n}}}{{{res_d}}}}} $$")

        elif operacao == "Multiplicação (x)":
            st.info("💡 **Regra:** Na multiplicação é direto! Numerador vezes Numerador, Denominador vezes Denominador.")
            res_n = n1 * n2
            res_d = d1 * d2
            st.markdown(rf"$$ \frac{{{n1} \cdot {n2}}}{{{d1} \cdot {d2}}} = \mathbf{{\frac{{{res_n}}}{{{res_d}}}}} $$")

        elif operacao == "Divisão (÷)":
            if n2 == 0:
                st.error("🚨 O numerador da segunda fração é 0, o que causaria uma divisão por zero!")
            else:
                st.info("💡 **Regra:** Na divisão, você conserva a primeira fração e multiplica pelo INVERSO da segunda.")
                st.markdown(rf"$$ \frac{{{n1}}}{{{d1}}} \cdot \frac{{{d2}}}{{{n2}}} $$")
                res_n = n1 * d2
                res_d = d1 * n2
                st.markdown(rf"$$ \frac{{{n1} \cdot {d2}}}{{{d1} \cdot {n2}}} = \mathbf{{\frac{{{res_n}}}{{{res_d}}}}} $$")

        # Simplificação Final (se aplicável)
        if 'res_n' in locals() and res_n != 0:
            mdc = math.gcd(abs(res_n), abs(res_d))
            if mdc > 1:
                st.markdown("---")
                st.markdown("**5. Simplificando o resultado final:**")
                st.markdown(rf"Dividindo cima e baixo por {mdc} (que é o Máximo Divisor Comum):")
                st.markdown(rf"$$ \frac{{{res_n} \div {mdc}}}{{{res_d} \div {mdc}}} = \mathbf{{\frac{{{res_n // mdc}}}{{{res_d // mdc}}}}} $$")

# Rodapé
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; font-size: 0.85rem; padding: 1rem;">
    🧮 <b>Matemática Visual</b> — Ferramenta educacional para estruturação de cálculos.
</div>
""", unsafe_allow_html=True)