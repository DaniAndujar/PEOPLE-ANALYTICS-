import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================
# CONFIGURACIÓN
# ==========================

st.set_page_config(
    page_title="People Analytics Dashboard",
    page_icon="👥",
    layout="wide"
)


# ==========================
# CARGA DE DATOS
# ==========================

@st.cache_data
def load_data():
    df = pd.read_csv(
        "WA_Fn-UseC_-HR-Employee-Attrition.csv"
    )
    return df


df = load_data()


# ==========================
# TÍTULO
# ==========================

st.title("👥 People Analytics Dashboard")

st.markdown(
"""
### Employee Attrition & Workforce Insights

Dashboard interactivo para analizar rotación,
perfil del talento y factores asociados a la salida de colaboradores.
"""
)


# ==========================
# SIDEBAR
# ==========================

st.sidebar.header("🔎 Filtros")


departamentos = st.sidebar.multiselect(
    "Departamento",
    df["Department"].unique(),
    default=df["Department"].unique()
)


generos = st.sidebar.multiselect(
    "Género",
    df["Gender"].unique(),
    default=df["Gender"].unique()
)


df_filter = df[
    (df["Department"].isin(departamentos)) &
    (df["Gender"].isin(generos))
]


# ==========================
# KPIs
# ==========================

total_empleados = len(df_filter)

salidas = len(
    df_filter[df_filter["Attrition"]=="Yes"]
)

rotacion = round(
    (salidas / total_empleados)*100,
    2
)

edad_promedio = round(
    df_filter["Age"].mean(),
    1
)


col1,col2,col3,col4 = st.columns(4)


col1.metric(
    "👥 Total Employees",
    total_empleados
)


col2.metric(
    "🚪 Employees Left",
    salidas
)


col3.metric(
    "📉 Attrition Rate",
    f"{rotacion}%"
)


col4.metric(
    "🎂 Average Age",
    edad_promedio
)



st.divider()


# ==========================
# TABS
# ==========================

tab1,tab2,tab3 = st.tabs(
[
"📊 Overview",
"👥 Workforce Analysis",
"📉 Attrition Analysis"
]
)



# ==========================
# TAB 1
# ==========================

with tab1:


    col1,col2 = st.columns(2)


    with col1:

        attrition_count = (
            df_filter["Attrition"]
            .value_counts()
            .reset_index()
        )

        attrition_count.columns=[
            "Status",
            "Employees"
        ]


        fig = px.pie(
            attrition_count,
            values="Employees",
            names="Status",
            hole=0.5,
            title="Employee Status"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    with col2:


        dept = (
            df_filter
            .groupby("Department")["Attrition"]
            .apply(
                lambda x:
                (x=="Yes").mean()*100
            )
            .reset_index()
        )


        dept.columns=[
            "Department",
            "Attrition %"
        ]


        fig = px.bar(
            dept,
            x="Department",
            y="Attrition %",
            title="Attrition by Department",
            text_auto=".1f"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )




# ==========================
# TAB 2
# ==========================

with tab2:


    col1,col2 = st.columns(2)


    with col1:


        fig = px.histogram(
            df_filter,
            x="Age",
            nbins=15,
            title="Employee Age Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


    with col2:


        gender = (
            df_filter["Gender"]
            .value_counts()
            .reset_index()
        )


        gender.columns=[
            "Gender",
            "Employees"
        ]


        fig = px.pie(
            gender,
            names="Gender",
            values="Employees",
            title="Employees by Gender"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    st.subheader(
        "Years at Company"
    )


    fig = px.histogram(
        df_filter,
        x="YearsAtCompany",
        title="Employee Tenure"
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



# ==========================
# TAB 3
# ==========================

with tab3:


    col1,col2 = st.columns(2)


    with col1:


        overtime = (
            df_filter
            .groupby("OverTime")["Attrition"]
            .apply(
                lambda x:
                (x=="Yes").mean()*100
            )
            .reset_index()
        )


        overtime.columns=[
            "OverTime",
            "Attrition %"
        ]


        fig = px.bar(
            overtime,
            x="OverTime",
            y="Attrition %",
            title="Attrition by Overtime"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )



    with col2:


        satisfaction = (
            df_filter
            .groupby("JobSatisfaction")
            ["Attrition"]
            .apply(
                lambda x:
                (x=="Yes").mean()*100
            )
            .reset_index()
        )


        satisfaction.columns=[
            "Job Satisfaction",
            "Attrition %"
        ]


        fig = px.line(
            satisfaction,
            x="Job Satisfaction",
            y="Attrition %",
            markers=True,
            title="Satisfaction vs Attrition"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )



st.divider()

st.caption(
"Developed with Python, Pandas, Plotly and Streamlit | People Analytics Portfolio Project"
)