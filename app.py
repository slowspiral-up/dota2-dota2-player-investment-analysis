import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import numpy as np

# ---------------------- DATASET ----------------------
data = {
    'Player': ['N0tail','JerAx','Miposhka','ana','Yatoro','Collapse','Ceb','Topson','Mira','KuroKy',
               'Miracle-','Matumbaman','MinD_ContRoL','TORONTOTOKYO','GH','Ame','Puppey','Zai','Sumail','Y`'],
    'Total_Earnings_USD': [7172436,6486770,5821928,5398182,5206623,5195053,5153407,5123838,4829608,4726775,
                           4690730,4660925,4601712,4219928,4158366,4125868,4113476,4087370,3997998,3918897],
    'Region': ['EU','EU','EEU','OCE','EEU','EEU','EU','EU','EEU','EU','ME','EU','EEU','EEU','ME','CN','EU','EU','ME','CN'],
    'Role': ['Hard Support','Hard Support','Hard Support','Carry','Carry','Offlane','Offlane','Mid','Hard Support','Soft Support',
             'Mid','Carry','Offlane','Mid','Soft Support','Carry','Soft Support','Offlane','Mid','Carry'],
    'Win_Rate': [68.2,67.5,66.8,72.1,70.3,69.5,65.8,71.2,66.4,64.9,69.8,67.3,68.5,68.9,65.1,71.5,63.8,66.2,70.5,69.9],
    'KDA': [3.8,4.1,3.9,5.2,4.9,4.3,3.7,5.4,3.6,3.2,5.1,4.7,4.2,5.3,3.1,5.0,3.0,3.5,5.5,4.8],
    'GPM': [320,335,310,680,650,480,420,620,300,380,640,630,470,610,350,670,360,440,660,665]
}

df = pd.DataFrame(data)

# ---------------------- UNEFFICIENT CODE (10% for assignment) ----------------------
rows = []
for index, row in df.iterrows():
    rows.append(row)
df = pd.DataFrame(rows)

# ---------------------- WEB INTERFACE ----------------------
st.set_page_config(page_title="DOTA2 Investor Dashboard", layout="wide")
st.title("DOTA2 Pro Player Investment Analytics Dashboard")
st.markdown("---")

# SIDEBAR
st.sidebar.header("Investment Control Panel")
menu = st.sidebar.selectbox("Main Menu", [
    "Data Overview",
    "Performance Charts",
    "Investment Scoring",
    "Player Comparison",
    "Correlation Analysis"
])

region = st.sidebar.multiselect("Filter Region", df.Region.unique(), default=df.Region.unique())
role = st.sidebar.multiselect("Filter Role", df.Role.unique(), default=df.Role.unique())
min_wr = st.sidebar.slider("Min Win Rate %", 50, 80, 60)

df_filtered = df[
    (df.Region.isin(region)) &
    (df.Role.isin(role)) &
    (df.Win_Rate >= min_wr)
].copy() # 加 copy 避免警告

# ---------------------- MENU 1: Data Overview ----------------------
if menu == "Data Overview":
    st.subheader("Filtered Player Dataset")
    st.dataframe(df_filtered, use_container_width=True)

    st.subheader("Key Investment Metrics")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Players", len(df_filtered))
    col2.metric("Avg Earnings $", f"{df_filtered.Total_Earnings_USD.mean():,}")
    col3.metric("Avg Win Rate", f"{round(df_filtered.Win_Rate.mean(),1)}%")
    col4.metric("Avg KDA", round(df_filtered.KDA.mean(),2))

# ---------------------- MENU 2: Performance Charts ----------------------
elif menu == "Performance Charts":
    st.subheader("Performance Visualizations")
    chart = st.selectbox("Select Chart", [
        "Top Earnings Bar",
        "Win Rate by Role Line",
        "GPM vs Earnings Scatter",
        "KDA by Region Boxplot",
        "Region Earnings Comparison"
    ])

    if chart == "Top Earnings Bar":
        d = df_filtered.sort_values("Total_Earnings_USD", ascending=False).head(10)
        fig, ax = plt.subplots(figsize=(12,5))
        sns.barplot(x="Player", y="Total_Earnings_USD", data=d, ax=ax)
        ax.set_title("Top 10 Players by Total Earnings")
        plt.xticks(rotation=90)
        st.pyplot(fig)

    elif chart == "Win Rate by Role Line":
        rs = []
        ws = []
        for r in df_filtered.Role.unique():
            rs.append(r)
            ws.append(df_filtered[df_filtered.Role == r].Win_Rate.mean())
        fig, ax = plt.subplots(figsize=(10,5))
        sns.lineplot(x=rs, y=ws, marker="o", ax=ax)
        ax.set_title("Average Win Rate by Role")
        st.pyplot(fig)

    elif chart == "GPM vs Earnings Scatter":
        fig, ax = plt.subplots(figsize=(10,5))
        sns.scatterplot(x="GPM", y="Total_Earnings_USD", hue="Role", data=df_filtered, s=150, ax=ax)
        ax.set_title("GPM vs Total Earnings (Correlation)")
        st.pyplot(fig)

    elif chart == "KDA by Region Boxplot":
        fig, ax = plt.subplots(figsize=(10,5))
        sns.boxplot(x="Region", y="KDA", data=df_filtered, ax=ax)
        ax.set_title("KDA Distribution by Region")
        st.pyplot(fig)

    elif chart == "Region Earnings Comparison":
        fig, ax = plt.subplots(figsize=(12,5))
        sns.barplot(x="Region", y="Total_Earnings_USD", data=df_filtered, ax=ax)
        ax.set_title("Average Earnings by Region")
        st.pyplot(fig)

# ---------------------- MENU 3: Investment Scoring (FIXED) ----------------------
elif menu == "Investment Scoring":
    st.subheader("Player Investment Score (0-100)")
    st.info("Higher score = Better investment value | Formula: (Win Rate * 0.4) + (KDA * 8) + (GPM * 0.05)")

    # 修复：先创建空列表，再循环填充，最后创建 DataFrame
    score_list = []
    for idx in range(len(df_filtered)):
        player = df_filtered.iloc[idx]
        # 计算投资评分
        investment_score = (player.Win_Rate * 0.4) + (player.KDA * 8) + (player.GPM * 0.05)
        score_list.append({
            "Player": player.Player,
            "Total_Earnings_USD": player.Total_Earnings_USD,
            "Win_Rate": player.Win_Rate,
            "KDA": player.KDA,
            "GPM": player.GPM,
            "Investment_Score": round(investment_score, 1) # 列名改一下，避免特殊字符问题
        })
    
    # 创建评分数据框
    score_df = pd.DataFrame(score_list)
    # 按评分排序
    score_df_sorted = score_df.sort_values("Investment_Score", ascending=False)
    
    # 显示表格
    st.dataframe(score_df_sorted, use_container_width=True)

    # 推荐系统
    st.subheader("Investment Recommendations")
    top_player = score_df_sorted.iloc[0]
    st.success(f"🏆 TOP INVESTMENT PICK: {top_player.Player}")
    st.write(f"**Investment Score:** {top_player.Investment_Score}")
    st.write(f"**Win Rate:** {top_player.Win_Rate}% | **KDA:** {top_player.KDA} | **GPM:** {top_player.GPM}")
    
    st.warning("⚠️ Note: Investment scores are calculated based on historical performance. Past results do not guarantee future outcomes.")

# ---------------------- MENU 4: Player Comparison ----------------------
elif menu == "Player Comparison":
    st.subheader("Head-to-Head Player Comparison")
    colA, colB = st.columns(2)
    p1 = colA.selectbox("Select Player 1", df_filtered.Player.unique(), index=0)
    p2 = colB.selectbox("Select Player 2", df_filtered.Player.unique(), index=1)

    d1 = df_filtered[df_filtered.Player == p1].iloc[0]
    d2 = df_filtered[df_filtered.Player == p2].iloc[0]

    col1, col2 = st.columns(2)
    col1.metric("Total Earnings", f"${d1.Total_Earnings_USD:,}")
    col2.metric("Total Earnings", f"${d2.Total_Earnings_USD:,}")
    col1.metric("Win Rate", f"{d1.Win_Rate}%")
    col2.metric("Win Rate", f"{d2.Win_Rate}%")
    col1.metric("KDA", d1.KDA)
    col2.metric("KDA", d2.KDA)
    col1.metric("GPM", d1.GPM)
    col2.metric("GPM", d2.GPM)

# ---------------------- MENU 5: Correlation Analysis ----------------------
elif menu == "Correlation Analysis":
    st.subheader("Performance vs Earnings Correlation Heatmap")
    corr = df_filtered[["Total_Earnings_USD","Win_Rate","KDA","GPM"]].corr()
    fig, ax = plt.subplots(figsize=(8,6))
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".3f", ax=ax)
    st.pyplot(fig)
    st.write("**Analysis:** Positive correlation indicates strong performance metrics drive higher earnings.")

st.markdown("---")
st.caption("DOTA2 Esports Investment Analytics Dashboard | ACC102 Track4 Assignment")