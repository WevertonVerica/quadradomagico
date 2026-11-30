import streamlit as st

N = 7
MAGIC_SUM = 175

st.set_page_config(page_title="Quadrado Mágico 7x7", layout="wide")

st.markdown("""
<style>

/* Remove os botões de limpar, diminuir e aumentar */
div[data-testid="stNumberInput"] button {
    display: none !important;
}

/* Remove as setinhas padrão do campo numérico */
input[type="number"]::-webkit-inner-spin-button,
input[type="number"]::-webkit-outer-spin-button {
    -webkit-appearance: none;
    margin: 0;
}

input[type="number"] {
    -moz-appearance: textfield;
}

</style>
""", unsafe_allow_html=True)

st.title("🔢 Quadrado Mágico 7×7")
st.caption("Preencha as casas com os números de 2 a 49. As somas de cada linha, coluna e diagonal principal devem possuir o mesmo valor.")

# Inicializa os valores no estado da sessão
if "board" not in st.session_state:
    st.session_state.board = [[None for _ in range(N)] for _ in range(N)]
    st.session_state.board[0][N // 2] = 1

def clear_board():
    # Limpa todas as casas do tabuleiro
    for r in range(N):
        for c in range(N):
            if r == 0 and c == N // 2:
                continue

            key = f"cell_{r}_{c}"

            # Limpa o valor armazenado no widget
            st.session_state[key] = None

    # Mantém o número 1 fixo
    st.session_state.board = [
        [None for _ in range(N)] for _ in range(N)
    ]
    st.session_state.board[0][N // 2] = 1

def get_board():
    values = []
    for r in range(N):
        row = []
        for c in range(N):
            if r == 0 and c == N // 2:
                row.append(1)
            else:
                value = st.session_state.get(f"cell_{r}_{c}", None)
                row.append(value)
        values.append(row)
    return values

# Tabuleiro e somas
board_cols = st.columns([7, 1.1])
with board_cols[0]:
    st.markdown("### Tabuleiro")

    for r in range(N):
        row_cols = st.columns(N + 1)
        for c in range(N):
            key = f"cell_{r}_{c}"
            if r == 0 and c == N // 2:
                row_cols[c].text_input(
                    f"Casa {r+1},{c+1}", value="1",
                    key="fixed_one", disabled=True,
                    label_visibility="collapsed"
                )
            else:
                row_cols[c].number_input(
                    f"Casa {r+1},{c+1}",
                    min_value=2, max_value=49,
                    step=1, value=None,
                    key=key,
                    label_visibility="collapsed",
                    placeholder="—"
                )

        current = get_board()
        row_values = current[r]
        if all(v is not None for v in row_values):
            total = sum(row_values)
            row_cols[N].markdown(
                f"**{'✓' if total == MAGIC_SUM else total}**"
            )
        else:
            row_cols[N].caption("—")

    # Somas das colunas
    current = get_board()
    col_sums = []
    for c in range(N):
        vals = [current[r][c] for r in range(N)]
        col_sums.append(sum(vals) if all(v is not None for v in vals) else None)

    col_sum_cols = st.columns(N + 1)
    for c, total in enumerate(col_sums):
        if total is None:
            col_sum_cols[c].caption("—")
        else:
            col_sum_cols[c].markdown(
                f"**{'✓' if total == MAGIC_SUM else total}**"
            )
    col_sum_cols[N].caption("Linhas")

with board_cols[1]:
    st.markdown("### Objetivo")
    st.write("Use cada número de 1 a 49 uma única vez.")

st.divider()

left, right = st.columns([1, 1])
with left:
    if st.button("✅ Verificar quadrado", type="primary", use_container_width=True):
        board = get_board()
        missing = [(r, c) for r in range(N) for c in range(N) if board[r][c] is None]
        if missing:
            st.warning(f"Tabuleiro incompleto: faltam {len(missing)} casas.")
        else:
            nums = [v for row in board for v in row]
            if sorted(nums) != list(range(1, 50)):
                st.error("Os números devem ser de 1 a 49, sem repetição.")
            else:
                row_ok = all(sum(board[r]) == MAGIC_SUM for r in range(N))
                col_ok = all(sum(board[r][c] for r in range(N)) == MAGIC_SUM for c in range(N))
                diag1 = sum(board[i][i] for i in range(N))
                diag2 = sum(board[i][N - 1 - i] for i in range(N))
                if row_ok and col_ok and diag1 == MAGIC_SUM and diag2 == MAGIC_SUM:
                    st.success("🎉 Parabéns! Você completou o quadrado mágico 7×7!")
                else:
                    st.error("Ainda não está correto. Confira as somas das linhas, colunas e diagonais.")
                    st.write(f"Diagonal principal: {diag1} / 175")
                    st.write(f"Diagonal secundária: {diag2} / 175")
                    st.write("Linhas:", [sum(row) for row in board])
                    st.write("Colunas:", [sum(board[r][c] for r in range(N)) for c in range(N)])

with right:
    st.button(
        "🧹 Limpar tabuleiro",
        use_container_width=True,
        on_click=clear_board
    )

st.caption("Dica: as somas aparecem ao lado das linhas e abaixo das colunas quando todas as casas correspondentes estiverem preenchidas.")
