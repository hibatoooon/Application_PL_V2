
import streamlit as st
import pulp
import numpy as np
import matplotlib.pyplot as plt
from itertools import combinations

# ============================================================
# OPTISOLVE - OPTIMISATION LINÉAIRE
# ============================================================

st.set_page_config(
    page_title="OptiSolve | Optimisation linéaire",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# DESIGN : MODE SOMBRE
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

:root {
    --fond: #0B1120;
    --panneau: #151F32;
    --panneau-2: #1C2940;
    --turquoise: #55D6BE;
    --texte: #F1F5F9;
    --secondaire: #A7B4C8;
    --bordure: #2B3A52;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: radial-gradient(ellipse at top left, #17243A 0%, #0B1120 48%);
    color: var(--texte);
}

[data-testid="stHeader"] {
    background: rgba(11,17,32,.92);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111B2D 0%, #182740 100%);
    border-right: 1px solid var(--bordure);
}

[data-testid="stSidebar"] * {
    color: #E8EEF7 !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #B8C6D9 !important;
}

[data-testid="stSidebar"] hr {
    border-color: var(--bordure);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

h1, h2, h3, h4, p, label, .stMarkdown,
[data-testid="stCaptionContainer"] {
    color: var(--texte);
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    letter-spacing: -.45px;
}

.hero {
    background: linear-gradient(120deg, #111B2D 0%, #1B2D49 68%, #14545A 100%);
    padding: 36px 40px;
    border: 1px solid #2B435B;
    border-radius: 22px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 18px 45px rgba(0,0,0,.24);
}

.hero-kicker {
    color: #70E1D0;
    font-size: .78rem;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 12px;
}

.hero h1 {
    color: #F8FAFC !important;
    font-size: 2.35rem;
    line-height: 1.18;
    margin: 0 0 12px;
}

.hero p {
    color: #C5D2E3;
    font-size: 1rem;
    max-width: 720px;
    margin: 0;
}

.eyebrow {
    color: var(--turquoise);
    font-weight: 800;
    font-size: .76rem;
    letter-spacing: 1.4px;
    margin-bottom: 5px;
}

.section-title {
    font-family: 'Manrope', sans-serif;
    color: #F1F5F9;
    font-weight: 800;
    font-size: 1.35rem;
    margin: 8px 0 14px;
}

.constraint-label {
    background: #203B4A;
    color: #8BE6D8;
    padding: 5px 10px;
    border: 1px solid #315C66;
    border-radius: 7px;
    font-size: .78rem;
    font-weight: 800;
    display: inline-block;
    margin-bottom: 10px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(21,31,50,.88);
    border: 1px solid var(--bordure);
    border-radius: 15px;
}

div.stButton > button {
    border-radius: 10px;
    font-weight: 700;
    min-height: 2.75rem;
    border: 1px solid #354760;
    background: #1B2940;
    color: #EAF1FA;
    transition: all .18s ease;
}

div.stButton > button[kind="primary"] {
    background: #168F88;
    border: 1px solid #168F88;
    color: white;
}

div.stButton > button[kind="primary"]:hover {
    background: #20A99F;
    border-color: #20A99F;
    color: white;
}

div.stButton > button:hover {
    border-color: var(--turquoise);
    color: white;
}

[data-testid="stMetric"] {
    background: #17243A;
    border: 1px solid var(--bordure);
    padding: 16px 18px;
    border-radius: 15px;
    box-shadow: 0 7px 20px rgba(0,0,0,.15);
}

[data-testid="stMetricLabel"] {
    color: #A7B4C8 !important;
}

[data-testid="stMetricValue"] {
    color: #70E1D0 !important;
    font-family: 'Manrope', sans-serif;
}

div[data-testid="stExpander"] {
    background: #151F32;
    border: 1px solid var(--bordure);
    border-radius: 13px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: transparent;
}

.stTabs [data-baseweb="tab"] {
    background: #17243A;
    border: 1px solid var(--bordure);
    border-radius: 9px 9px 0 0;
    padding: 10px 18px;
    color: #DCE6F2;
}

.stTabs [aria-selected="true"] {
    color: #70E1D0 !important;
    border-bottom: 3px solid #55D6BE !important;
}

input, textarea, [data-baseweb="select"] > div {
    background-color: #111C2E !important;
    color: #F1F5F9 !important;
    border-color: #354760 !important;
}

[data-baseweb="popover"], [data-baseweb="menu"] {
    background: #17243A !important;
}

[data-baseweb="menu"] * {
    color: #F1F5F9 !important;
}

.stSelectbox label, .stNumberInput label,
.stRadio label {
    color: #DCE6F2 !important;
}

.stAlert {
    border-radius: 12px;
}

.footer {
    color: #8393AA;
    text-align: center;
    font-size: .78rem;
    padding-top: 28px;
}

@media (max-width: 700px) {
    .hero {
        padding: 25px 22px;
    }

    .hero h1 {
        font-size: 1.8rem;
    }
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# BARRE LATÉRALE
# ============================================================

with st.sidebar:

    st.markdown("""
    <div style="padding: 12px 4px 22px 4px;">
        <div style="font-family:'Manrope';font-size:1.75rem;font-weight:800;color:white;">
            ◈ Opti<span style="color:#63D7CC;">Solve</span>
        </div>
        <div style="font-size:.72rem;letter-spacing:1.7px;color:#AFC2D9;margin-top:3px;">
            ATELIER D’OPTIMISATION
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        ["Accueil", "Guide d'utilisation"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("**À propos**")

    st.caption(
        "Un espace simple pour formuler, résoudre et visualiser "
        "un problème de programmation linéaire."
    )

    st.markdown("---")
    st.caption("Projet académique • Python + Streamlit + PuLP")


# ============================================================
# EN-TÊTE PRINCIPALE
# ============================================================

st.markdown("""
<div class="hero">
    <div class="hero-kicker">
        OPTIMISATION LINÉAIRE · ESPACE DE TRAVAIL
    </div>

    <h1>
        Transformez vos contraintes<br>
        en décisions optimales.
    </h1>

    <p>
        Définissez votre fonction objectif, ajoutez vos contraintes
        et laissez OptiSolve rechercher la meilleure solution
        puis représenter votre région réalisable.
    </p>
</div>
""", unsafe_allow_html=True)


# ============================================================
# GUIDE D'UTILISATION
# ============================================================

if page == "Guide d'utilisation":

    st.markdown(
        '<div class="eyebrow">PRISE EN MAIN</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Comment utiliser OptiSolve ?</div>',
        unsafe_allow_html=True
    )

    guide1, guide2 = st.columns(2)

    with guide1:

        with st.container(border=True):

            st.markdown("### 01 · Définir l'objectif")

            st.write(
                "Choisissez la maximisation ou la minimisation, "
                "puis saisissez les coefficients de x₁ et x₂."
            )

        with st.container(border=True):

            st.markdown("### 02 · Ajouter les contraintes")

            st.write(
                "Pour chaque contrainte, renseignez les coefficients, "
                "le signe et le second membre."
            )

    with guide2:

        with st.container(border=True):

            st.markdown("### 03 · Lancer la résolution")

            st.write(
                "Cliquez sur « Résoudre le problème ». "
                "Le solveur PuLP cherche une solution optimale."
            )

        with st.container(border=True):

            st.markdown("### 04 · Lire les résultats")

            st.write(
                "Consultez le statut, les valeurs optimales, "
                "le graphique et le tableau des sommets."
            )

    st.info(
        "Rappel : les variables x₁ et x₂ sont considérées positives ou nulles."
    )

    st.markdown(
        '<div class="footer">OptiSolve · Espace d’optimisation linéaire</div>',
        unsafe_allow_html=True
    )

    st.stop()


# ============================================================
# 1. FONCTION OBJECTIF
# ============================================================

st.markdown(
    '<div class="eyebrow">01 / MODÈLE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-title">Définir la fonction objectif</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    col_sens, col_c1, col_c2 = st.columns([1.3, 1, 1])

    with col_sens:
        sens = st.selectbox(
            "Type d'optimisation",
            ["Maximisation", "Minimisation"]
        )

    with col_c1:
        c1 = st.number_input(
            "Coefficient de x₁",
            value=5.0,
            key="objective_c1"
        )

    with col_c2:
        c2 = st.number_input(
            "Coefficient de x₂",
            value=4.0,
            key="objective_c2"
        )

    st.markdown(
        f"""
        <div style='background:#203B4A;
                    border:1px solid #315C66;
                    border-radius:11px;
                    padding:13px 16px;
                    color:#8BE6D8;
                    font-weight:700;'>
            Fonction objectif : &nbsp;
            Z = {c1:g} x₁ + {c2:g} x₂
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# 2. CONTRAINTES
# ============================================================

st.markdown(
    '<div class="eyebrow" style="margin-top:28px;">02 / CONTRAINTES</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-title">Construire les contraintes</div>',
    unsafe_allow_html=True
)

st.caption(
    "Saisissez les coefficients de chaque contrainte. "
    "Vous pouvez ajouter jusqu'à 10 contraintes."
)

valeurs_initiales = [
    (8.0, -3.0, "<=", 48.0),
    (1.0, 0.0, "<=", 9.0),
    (2.0, 4.0, "<=", 36.0),
    (2.0, 5.0, ">=", 10.0),
    (-1.0, 1.0, "<=", 5.0)
]

if "nombre" not in st.session_state:
    st.session_state.nombre = 5


btn_add, btn_remove, count_col = st.columns([1.2, 1.2, 2.2])

with btn_add:

    if st.button(
        "＋ Ajouter une contrainte",
        use_container_width=True
    ):

        if st.session_state.nombre < 10:
            st.session_state.nombre += 1
        else:
            st.warning("Maximum : 10 contraintes.")


with btn_remove:

    if st.button(
        "－ Supprimer la dernière",
        use_container_width=True
    ):

        if st.session_state.nombre > 1:
            st.session_state.nombre -= 1


with count_col:

    st.markdown(
        f"""
        <div style='padding:10px 4px;
                    color:#A7B4C8;
                    font-size:.88rem;
                    text-align:right;'>
            <b style='color:#70E1D0;'>
                {st.session_state.nombre}
            </b>
            contrainte(s) active(s) · maximum 10
        </div>
        """,
        unsafe_allow_html=True
    )


contraintes = []

for i in range(st.session_state.nombre):

    if i < len(valeurs_initiales):
        a0, b0, s0, d0 = valeurs_initiales[i]
    else:
        a0, b0, s0, d0 = 1.0, 1.0, "<=", 10.0

    with st.container(border=True):

        st.markdown(
            f'<span class="constraint-label">CONTRAINTE {i+1:02d}</span>',
            unsafe_allow_html=True
        )

        col_a, col_b, col_sign, col_d = st.columns([1, 1, .8, 1])

        with col_a:
            a = st.number_input(
                "Coefficient de x₁",
                value=a0,
                key=f"a_{i}"
            )

        with col_b:
            b = st.number_input(
                "Coefficient de x₂",
                value=b0,
                key=f"b_{i}"
            )

        with col_sign:
            signe = st.selectbox(
                "Signe de la contrainte",
                ["<=", ">=", "="],
                index=["<=", ">=", "="].index(s0),
                key=f"signe_{i}"
            )

        with col_d:
            d = st.number_input(
                "Valeur du second membre",
                value=d0,
                key=f"d_{i}"
            )

        if b == 0:
            st.caption(f"Écriture : {a:g} x₁ {signe} {d:g}")
        else:
            st.caption(
                f"Écriture : {a:g} x₁ + {b:g} x₂ {signe} {d:g}"
            )

        contraintes.append((a, b, signe, d))


# ============================================================
# 3. VÉRIFICATION DE LA RÉGION RÉALISABLE
# ============================================================

def est_realisable(x, y, contraintes):

    if x < -1e-7 or y < -1e-7:
        return False

    for a, b, signe, d in contraintes:

        valeur = a*x + b*y

        if signe == "<=" and valeur > d + 1e-7:
            return False

        if signe == ">=" and valeur < d - 1e-7:
            return False

        if signe == "=" and abs(valeur-d) > 1e-7:
            return False

    return True


# ============================================================
# 4. CALCUL DES SOMMETS
# ============================================================

def calculer_sommets(contraintes):

    lignes = [(1, 0, 0), (0, 1, 0)]

    for a, b, signe, d in contraintes:
        lignes.append((a, b, d))

    sommets = []

    for l1, l2 in combinations(lignes, 2):

        A = np.array([
            [l1[0], l1[1]],
            [l2[0], l2[1]]
        ], dtype=float)

        B = np.array([l1[2], l2[2]], dtype=float)

        if abs(np.linalg.det(A)) < 1e-9:
            continue

        point = np.linalg.solve(A, B)

        x, y = point

        if est_realisable(x, y, contraintes):

            if not any(np.allclose(point, p) for p in sommets):
                sommets.append(point)

    return sommets


# ============================================================
# 5. CONSTRUCTION DE LA RÉGION RÉALISABLE
# ============================================================

def decouper_polygone(poly, a, b, c):

    resultat = []

    if len(poly) == 0:
        return resultat

    for i in range(len(poly)):

        P = np.array(poly[i])
        Q = np.array(poly[(i+1) % len(poly)])

        vp = a*P[0] + b*P[1] - c
        vq = a*Q[0] + b*Q[1] - c

        dedans_p = vp <= 1e-8
        dedans_q = vq <= 1e-8

        if dedans_p and dedans_q:
            resultat.append(Q)

        elif dedans_p and not dedans_q:
            t = vp / (vp-vq)
            resultat.append(P + t*(Q-P))

        elif not dedans_p and dedans_q:
            t = vp / (vp-vq)
            resultat.append(P + t*(Q-P))
            resultat.append(Q)

    return resultat


# ============================================================
# 6. RÉSOLUTION DU PROBLÈME
# ============================================================

st.markdown(
    '<div class="eyebrow" style="margin-top:30px;">03 / RÉSOLUTION</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-title">Lancer l’optimisation</div>',
    unsafe_allow_html=True
)

solve_col, note_col = st.columns([1, 2])

with solve_col:

    lancer = st.button(
        "⚡  Résoudre le problème",
        type="primary",
        use_container_width=True
    )

with note_col:

    st.caption(
        "Le solveur analyse votre modèle et recherche une solution "
        "qui respecte toutes les contraintes."
    )


if lancer:

    if c1 == 0 and c2 == 0:

        st.error(
            "La fonction objectif doit avoir au moins un coefficient non nul."
        )

    elif all(a == 0 and b == 0 for a, b, _, _ in contraintes):

        st.error(
            "Les contraintes ne doivent pas toutes avoir des coefficients nuls."
        )

    else:

        probleme = pulp.LpProblem(
            "Probleme_lineaire",
            pulp.LpMaximize if sens == "Maximisation"
            else pulp.LpMinimize
        )

        x1 = pulp.LpVariable("x1", lowBound=0)
        x2 = pulp.LpVariable("x2", lowBound=0)

        probleme += c1*x1 + c2*x2

        for i, (a, b, signe, d) in enumerate(contraintes):

            expression = a*x1 + b*x2

            if signe == "<=":
                probleme += expression <= d, f"C{i+1}"

            elif signe == ">=":
                probleme += expression >= d, f"C{i+1}"

            else:
                probleme += expression == d, f"C{i+1}"

        try:
            probleme.solve()

        except Exception as e:

            st.error("Impossible de lancer le solveur PuLP.")
            st.code(str(e))

            st.info(
                'Si le solveur CBC est absent, exécute cette commande : '
                'python -m pip install "pulp[cbc]"'
            )

            st.stop()

        statut = pulp.LpStatus[probleme.status]

        st.markdown("---")

        st.markdown(
            '<div class="eyebrow">RAPPORT DE RÉSOLUTION</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-title">Résultats de la résolution</div>',
            unsafe_allow_html=True
        )

        if statut == "Optimal":

            X = pulp.value(x1)
            Y = pulp.value(x2)
            Z = pulp.value(probleme.objective)

            st.success(
                "Solution optimale trouvée. Toutes les contraintes sont satisfaites."
            )

            m1, m2, m3 = st.columns(3)

            m1.metric("Valeur optimale de x₁", f"{X:.3f}")
            m2.metric("Valeur optimale de x₂", f"{Y:.3f}")
            m3.metric("Valeur optimale Z", f"{Z:.3f}")

        elif statut == "Infeasible":

            st.error(
                "Le problème ne possède aucune solution réalisable. "
                "Vérifiez les contraintes."
            )

        elif statut == "Unbounded":

            st.warning(
                "Le problème est non borné : "
                "il n'existe pas de valeur optimale finie."
            )

        else:

            st.warning(
                f"Le solveur a terminé avec le statut : "
                f"{'Solution optimale' if statut == 'Optimal' else 'Irréalisable' if statut == 'Infeasible' else 'Non borné' if statut == 'Unbounded' else statut}"
            )


        # ====================================================
        # 7. GRAPHIQUE
        # ====================================================

        st.markdown(
            '<div class="section-title" style="margin-top:26px;">'
            'Visualisation graphique</div>',
            unsafe_allow_html=True
        )

        sommets = calculer_sommets(contraintes)

        xmax = max([p[0] for p in sommets] + [10]) * 1.25 + 1
        ymax = max([p[1] for p in sommets] + [10]) * 1.25 + 1

        fig, ax = plt.subplots(figsize=(10, 6.5))

        fig.patch.set_facecolor("#111C2E")
        ax.set_facecolor("#17243A")

        xx = np.linspace(0, xmax, 500)

        for i, (a, b, signe, d) in enumerate(contraintes):

            if abs(b) > 1e-9:

                yy = (d-a*xx)/b

                ax.plot(
                    xx, yy,
                    linewidth=1.8,
                    label=f"C{i+1}: {a:g}x₁ + {b:g}x₂ = {d:g}"
                )

            elif abs(a) > 1e-9:

                ax.axvline(d/a, linewidth=1.8, label=f"C{i+1}")


        # Région réalisable

        poly = [
            [0, 0],
            [xmax, 0],
            [xmax, ymax],
            [0, ymax]
        ]

        for a, b, signe, d in contraintes:

            if signe == "<=":

                poly = decouper_polygone(poly, a, b, d)

            elif signe == ">=":

                poly = decouper_polygone(poly, -a, -b, -d)

            else:

                poly = decouper_polygone(poly, a, b, d)
                poly = decouper_polygone(poly, -a, -b, -d)


        if len(poly) >= 3:

            poly = np.array(poly)

            ax.fill(
                poly[:, 0],
                poly[:, 1],
                color="#55D6BE",
                alpha=0.17,
                label="Région réalisable"
            )

            ax.plot(
                np.append(poly[:, 0], poly[0, 0]),
                np.append(poly[:, 1], poly[0, 1]),
                color="#55D6BE",
                linewidth=1.5
            )

        elif len(poly) > 0:

            poly = np.array(poly)

            ax.scatter(
                poly[:, 0],
                poly[:, 1],
                color="#55D6BE",
                label="Région réalisable"
            )


        # Sommets de la région réalisable

        if sommets:

            sx = [p[0] for p in sommets]
            sy = [p[1] for p in sommets]

            ax.scatter(
                sx, sy,
                color="#78A9FF",
                edgecolor="#DCE6F2",
                linewidth=1.2,
                s=65,
                label="Sommets de la région réalisable",
                zorder=4
            )

            for x, y in sommets:

                ax.annotate(
                    f"({x:.2f}, {y:.2f})",
                    (x, y),
                    xytext=(6, 7),
                    textcoords="offset points",
                    fontsize=8,
                    color="#DCE6F2"
                )


        # Solution optimale

        if statut == "Optimal":

            ax.scatter(
                X, Y,
                color="#FF8295",
                marker="*",
                s=260,
                edgecolor="#DCE6F2",
                linewidth=0.8,
                label="Solution optimale",
                zorder=6
            )

            # Droite de la fonction objectif

            if abs(c2) > 1e-9:

                yy = (Z-c1*xx)/c2

                ax.plot(
                    xx, yy,
                    "--",
                    color="#FF8295",
                    linewidth=2,
                    label="Fonction objectif"
                )

            elif abs(c1) > 1e-9:

                ax.axvline(
                    Z/c1,
                    linestyle="--",
                    color="#FF8295",
                    linewidth=2,
                    label="Fonction objectif"
                )


        ax.set_xlim(0, xmax)
        ax.set_ylim(0, ymax)

        ax.set_xlabel(
            "Variable x₁",
            fontsize=10,
            labelpad=9,
            color="#E2EAF4"
        )

        ax.set_ylabel(
            "Variable x₂",
            fontsize=10,
            labelpad=9,
            color="#E2EAF4"
        )

        ax.set_title(
            "Région réalisable et solution optimale",
            fontsize=13,
            fontweight="bold",
            color="#F1F5F9",
            pad=15
        )

        ax.grid(
            True,
            linestyle="--",
            color="#52627A",
            alpha=0.35
        )

        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["left", "bottom"]].set_color("#DCE4ED")

        ax.tick_params(colors="#C7D3E3")

        ax.legend(
            frameon=True,
            facecolor="#1B2940",
            edgecolor="#40516B",
            fontsize=8,
            loc="best"
        )

        st.pyplot(fig, use_container_width=True)
        plt.close(fig)


        # ====================================================
        # 8. TABLEAU DES SOMMETS
        # ====================================================

        st.markdown(
            '<div class="section-title" style="margin-top:24px;">'
            'Analyse des sommets</div>',
            unsafe_allow_html=True
        )

        if sommets:

            lignes_table = []

            for i, (x, y) in enumerate(sommets):

                valeur = c1*x + c2*y

                lignes_table.append({
                    "Sommet": f"S{i+1}",
                    "x₁": round(float(x), 3),
                    "x₂": round(float(y), 3),
                    "Z": round(float(valeur), 3)
                })

            st.dataframe(
                lignes_table,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("Aucun sommet réalisable trouvé.")


# ============================================================
# PIED DE PAGE
# ============================================================

st.markdown(
    '<div class="footer">'
    'OPTISOLVE · Optimisation linéaire · Réalisé avec Python et Streamlit'
    '</div>',
    unsafe_allow_html=True
)
