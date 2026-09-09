
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Food Social Media Analytics", page_icon="🍴", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("food_social_media_data_enhanced.csv")
    df["Post_DateTime"] = pd.to_datetime(df["Post_DateTime"], errors="coerce")
    return df

df = load_data()

# ---------- Styling ----------
st.markdown("""
<style>
.block-container {padding-top: 1.2rem; padding-bottom: 2rem;}
[data-testid="stSidebar"] {border-right: 1px solid #e8edf3;}
.kpi {
    background: #ffffff;
    border: 1px solid #e6ebf1;
    border-radius: 14px;
    padding: 16px 18px;
    box-shadow: 0 2px 8px rgba(20,30,50,.04);
    min-height: 105px;
}
.kpi-label {font-size: 13px; color: #667085; margin-bottom: 7px;}
.kpi-value {font-size: 27px; font-weight: 700; color: #172033;}
.kpi-sub {font-size: 11px; color: #98a2b3; margin-top: 5px;}
.section {font-size: 18px; font-weight: 700; color: #172033; margin: 8px 0 4px;}
.small-note {font-size: 12px; color: #667085;}
</style>
""", unsafe_allow_html=True)

def money(v): return f"{v:,.0f}"
def pct(v): return f"{v:.2%}"
def avg(v): return f"{v:,.2f}"

def kpi(label, value, sub=""):
    st.markdown(
        f'<div class="kpi"><div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div>',
        unsafe_allow_html=True
    )

def select_filter(label, col):
    vals = sorted(df[col].dropna().astype(str).unique().tolist())
    return st.sidebar.multiselect(label, vals, default=[])

# ---------- Sidebar / Page ----------
st.sidebar.title("🍴 Analytics")
page = st.sidebar.radio("Dashboard", ["Overview", "Content Performance", "Audience & Sentiment"])

st.sidebar.markdown("---")

# Common filter helper
def apply_filters(data, filters):
    x = data.copy()
    for col, selected in filters.items():
        if selected:
            x = x[x[col].astype(str).isin(selected)]
    return x

if page == "Overview":
    st.title("Food Social Media Analytics")
    st.caption("Overview of food-brand social media activity, engagement and virality.")

    filters = {
        "Brand_Name": select_filter("Brand", "Brand_Name"),
        "Region": select_filter("Region", "Region"),
        "Quarter": select_filter("Quarter", "Quarter"),
        "Campaign_Type": select_filter("Campaign Type", "Campaign_Type"),
    }
    d = apply_filters(df, filters)

    if d.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    cols = st.columns(5)
    with cols[0]: kpi("Total Posts", f"{len(d):,}", "Filtered posts")
    with cols[1]: kpi("Total Engagement", f"{d['Total_Engagement'].sum():,.0f}", "Likes + shares + comments")
    with cols[2]: kpi("Avg Engagement Rate", pct(d["Engagement_Rate"].mean()), "Average")
    with cols[3]: kpi("Avg Sentiment", avg(d["Sentiment_Score"].mean()), "Average score")
    with cols[4]: kpi("Avg Virality", avg(d["Virality_Score"].mean()), "Average score")

    st.markdown('<div class="section">Engagement Trend</div>', unsafe_allow_html=True)
    monthly = (d.dropna(subset=["Post_DateTime"])
                 .assign(MonthDate=lambda x: x["Post_DateTime"].dt.to_period("M").dt.to_timestamp())
                 .groupby("MonthDate", as_index=False)["Total_Engagement"].sum())
    fig = px.line(monthly, x="MonthDate", y="Total_Engagement", markers=True,
                  labels={"MonthDate":"Month", "Total_Engagement":"Total Engagement"})
    fig.update_layout(height=360, margin=dict(l=10,r=10,t=20,b=10), hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="section">Brand Performance</div>', unsafe_allow_html=True)
        brand = (d.groupby("Brand_Name", as_index=False)["Total_Engagement"].sum()
                   .sort_values("Total_Engagement", ascending=True))
        fig = px.bar(brand, x="Total_Engagement", y="Brand_Name", orientation="h",
                     labels={"Total_Engagement":"Engagement", "Brand_Name":"Brand"})
        fig.update_layout(height=360, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.markdown('<div class="section">Food Category Performance</div>', unsafe_allow_html=True)
        cat = (d.groupby("Food_Category", as_index=False)["Total_Engagement"].sum()
                 .sort_values("Total_Engagement", ascending=False))
        fig = px.bar(cat, x="Food_Category", y="Total_Engagement",
                     labels={"Food_Category":"Food Category", "Total_Engagement":"Engagement"})
        fig.update_layout(height=360, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="section">Engagement Category</div>', unsafe_allow_html=True)
        ec = d["Engagement_Category"].value_counts().reset_index()
        ec.columns = ["Engagement_Category", "Posts"]
        fig = px.pie(ec, names="Engagement_Category", values="Posts", hole=.55)
        fig.update_layout(height=330, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)
    with c4:
        st.markdown('<div class="section">Campaign Performance</div>', unsafe_allow_html=True)
        camp = (d.groupby("Campaign_Type", as_index=False)
                  .agg(Engagement=("Total_Engagement","sum"), Rate=("Engagement_Rate","mean"))
                  .sort_values("Engagement", ascending=False))
        fig = px.bar(camp, x="Campaign_Type", y="Engagement",
                     hover_data={"Rate":":.2%"})
        fig.update_layout(height=330, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)

elif page == "Content Performance":
    st.title("Content Performance")
    st.caption("Compare post formats, themes, reactions and top-performing content.")

    filters = {
        "Brand_Name": select_filter("Brand", "Brand_Name"),
        "Food_Category": select_filter("Food Category", "Food_Category"),
        "Post_Type": select_filter("Post Type", "Post_Type"),
        "Campaign_Type": select_filter("Campaign Type", "Campaign_Type"),
    }
    d = apply_filters(df, filters)
    if d.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    cols = st.columns(5)
    with cols[0]: kpi("Likes", f"{d['Total_Likes'].sum():,.0f}")
    with cols[1]: kpi("Shares", f"{d['Total_Shares'].sum():,.0f}")
    with cols[2]: kpi("Comments", f"{d['Total_Comments'].sum():,.0f}")
    with cols[3]: kpi("Engagement", f"{d['Total_Engagement'].sum():,.0f}")
    with cols[4]: kpi("Performance Score", avg(d["Performance_Score"].mean()))

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="section">Engagement by Post Type</div>', unsafe_allow_html=True)
        x = d.groupby("Post_Type", as_index=False)["Total_Engagement"].mean()
        fig = px.bar(x, x="Post_Type", y="Total_Engagement")
        fig.update_layout(height=350, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.markdown('<div class="section">Performance by Content Theme</div>', unsafe_allow_html=True)
        x = d.groupby("Content_Theme", as_index=False)["Performance_Score"].mean().sort_values("Performance_Score", ascending=False)
        fig = px.bar(x, x="Content_Theme", y="Performance_Score")
        fig.update_layout(height=350, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="section">Virality by Post Type</div>', unsafe_allow_html=True)
        x = d.groupby("Post_Type", as_index=False)["Virality_Score"].mean()
        fig = px.bar(x, x="Post_Type", y="Virality_Score")
        fig.update_layout(height=330, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)
    with c4:
        st.markdown('<div class="section">Time Period Comparison</div>', unsafe_allow_html=True)
        x = d.groupby("Time_Period", as_index=False)["Total_Engagement"].mean().sort_values("Total_Engagement", ascending=False)
        fig = px.bar(x, x="Time_Period", y="Total_Engagement")
        fig.update_layout(height=330, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section">Top 10 Posts</div>', unsafe_allow_html=True)
    top = (d.sort_values("Total_Engagement", ascending=False)
             [["Post_ID","Brand_Name","Post_Type","Content_Theme","Total_Likes","Total_Shares",
               "Total_Comments","Total_Engagement","Virality_Score"]].head(10).copy())
    st.dataframe(top, use_container_width=True, hide_index=True)

elif page == "Audience & Sentiment":
    st.title("Audience & Sentiment")
    st.caption("Understand who engages, how they react, and where sentiment is strongest.")

    filters = {
        "Region": select_filter("Region", "Region"),
        "Age_Group": select_filter("Age Group", "Age_Group"),
        "Gender": select_filter("Gender", "Gender"),
        "Device_Type": select_filter("Device Type", "Device_Type"),
        "Day_Type": select_filter("Day Type", "Day_Type"),
    }
    d = apply_filters(df, filters)
    if d.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    age_mean = d.groupby("Age_Group")["Total_Engagement"].mean()
    region_mean = d.groupby("Region")["Total_Engagement"].mean()
    best_age = age_mean.idxmax()
    best_region = region_mean.idxmax()

    cols = st.columns(4)
    with cols[0]: kpi("Positive Reactions", f"{d['Positive_Reactions'].sum():,.0f}")
    with cols[1]: kpi("Avg Sentiment", avg(d["Sentiment_Score"].mean()))
    with cols[2]: kpi("Best Age Group", str(best_age))
    with cols[3]: kpi("Best Region", str(best_region))

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="section">Age Group Engagement</div>', unsafe_allow_html=True)
        x = d.groupby("Age_Group", as_index=False)["Total_Engagement"].mean()
        fig = px.bar(x, x="Age_Group", y="Total_Engagement")
        fig.update_layout(height=350, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.markdown('<div class="section">Gender Engagement</div>', unsafe_allow_html=True)
        x = d.groupby("Gender", as_index=False)["Total_Engagement"].mean()
        fig = px.bar(x, x="Gender", y="Total_Engagement")
        fig.update_layout(height=350, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="section">Regional Performance</div>', unsafe_allow_html=True)
        x = d.groupby("Region", as_index=False).agg(
            Engagement=("Total_Engagement","mean"),
            Sentiment=("Sentiment_Score","mean")
        ).sort_values("Engagement", ascending=False)
        fig = px.bar(x, x="Region", y="Engagement", hover_data={"Sentiment":":.2f"})
        fig.update_layout(height=330, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)
    with c4:
        st.markdown('<div class="section">Sentiment Distribution</div>', unsafe_allow_html=True)
        fig = px.histogram(d, x="Sentiment_Score", nbins=20)
        fig.update_layout(height=330, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)

    c5, c6 = st.columns(2)
    with c5:
        st.markdown('<div class="section">Reaction Breakdown</div>', unsafe_allow_html=True)
        reactions = pd.DataFrame({
            "Reaction": ["Love", "Yummy", "Dislike"],
            "Count": [d["Reaction_Love"].sum(), d["Reaction_Yummy"].sum(), d["Reaction_Dislike"].sum()]
        })
        fig = px.bar(reactions, x="Reaction", y="Count")
        fig.update_layout(height=330, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)
    with c6:
        st.markdown('<div class="section">Device Type Performance</div>', unsafe_allow_html=True)
        x = d.groupby("Device_Type", as_index=False)["Total_Engagement"].mean().sort_values("Total_Engagement", ascending=False)
        fig = px.bar(x, x="Device_Type", y="Total_Engagement")
        fig.update_layout(height=330, margin=dict(l=10,r=10,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section">Weekend vs Weekday</div>', unsafe_allow_html=True)
    x = d.groupby("Day_Type", as_index=False).agg(
        Engagement=("Total_Engagement","mean"),
        Sentiment=("Sentiment_Score","mean"),
        Posts=("Post_ID","count")
    )
    st.dataframe(x, use_container_width=True, hide_index=True)

st.sidebar.markdown("---")
st.sidebar.caption(f"{len(df):,} total records • {len(df.columns)} columns")
