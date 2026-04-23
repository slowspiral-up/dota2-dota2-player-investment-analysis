# DOTA2 Pro Player Performance & Earnings Analysis
An interactive data analytics dashboard for exploring professional DOTA 2 player statistics, earnings, and performance metrics.

## 1. Project Overview
This project analyzes top-tier professional DOTA 2 players to identify patterns between in-game performance (KDA, GPM, win rate) and real-world career earnings. The analysis supports esports analysts, team managers, fans, and researchers in understanding player value and regional competitiveness.

## 2. Dataset Description
- Source: EsportsEarnings.com, Dotabuff, Liquipedia (accessed April 2026)
- Sample size: 25 top professional players
- Variables:
  - Player: In-game ID
  - Total_Earnings_USD: Total career prize money in USD
  - Region: Geographic competitive region
  - Role: In-game position (Carry, Mid, Offlane, Soft Support, Hard Support)
  - Win_Rate: Professional match win rate (%)
  - KDA: Kill / Death / Assist ratio
  - GPM: Gold per minute

## 3. Analytical Methods
The project uses Python for full data workflow:
- Data loading and structured formatting
- Descriptive statistics
- Grouped aggregation by region and role
- Correlation analysis between performance and earnings
- Data visualization (bar, line, scatter, boxplot)
- Interactive filtering via Streamlit dashboard

## 4. Key Findings
- Carry and Mid players generally achieve higher GPM, KDA, and earnings.
- European (EU) and Eastern European (EEU) regions show the highest average earnings.
- GPM and KDA are positively correlated with total career earnings.
- Hard Support players display lower individual metrics but consistent high win rates in team environments.

## 5. Visualizations Included
1. Top 10 Players by Earnings (Bar Chart)
2. Average Win Rate by Role (Line Chart)
3. GPM vs Total Earnings (Scatter Plot)
4. KDA Distribution by Region (Boxplot)
5. Average Earnings by Region (Bar Chart)

## 6. How to Run the Interactive Dashboard
1. Install required packages:
   pip install -r requirements.txt
2. Launch the app:
   streamlit run app.py
3. Use the sidebar to filter regions, roles, and switch between charts.

## 7. File Structure
- dota2_analysis.ipynb: Full analytical notebook with tables and charts
- app.py: Streamlit interactive dashboard
- requirements.txt: Dependencies
- README.md: Project documentation

## 8. Limitations & Improvements
- Limited to top 25 players; larger samples would improve robustness.
- Salary and contract values are not publicly disclosed.
- Future versions can include time-series earnings, hero stats, and tournament performance.
- Additional filters such as age, years pro, and team history could enrich insights.