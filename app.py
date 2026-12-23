from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Campaign ROI Analyzer",layout="wide")
st.title("Marketing Campaign ROI Analyzer")
st.caption("Compare channels and customer segments using funnel and return metrics.")
p=Path("data/campaigns.csv")
if not p.exists():
    st.warning("Run `python generate_data.py` first.")
    st.stop()
df=pd.read_csv(p,parse_dates=["date"])
channels=st.sidebar.multiselect("Channels",sorted(df.channel.unique()),default=sorted(df.channel.unique()))
segments=st.sidebar.multiselect("Customer segments",sorted(df.segment.unique()),default=sorted(df.segment.unique()))
d=df[df.channel.isin(channels)&df.segment.isin(segments)]
if d.empty:
    st.info("No campaigns match the selected filters.")
    st.stop()
spend=d.spend.sum(); revenue=d.revenue.sum(); clicks=d.clicks.sum()
conversions=d.conversions.sum()
roas=revenue/spend if spend else 0
ctr=clicks/d.impressions.sum() if d.impressions.sum() else 0
cvr=conversions/clicks if clicks else 0
c1,c2,c3,c4,c5=st.columns(5)
c1.metric("Ad spend",f"${spend:,.0f}")
c2.metric("Revenue",f"${revenue:,.0f}")
c3.metric("ROAS",f"{roas:.2f}x")
c4.metric("Click-through rate",f"{ctr:.2%}")
c5.metric("Click-to-conversion",f"{cvr:.2%}")
by=d.groupby("channel",as_index=False).agg(spend=("spend","sum"),revenue=("revenue","sum"),clicks=("clicks","sum"),conversions=("conversions","sum"))
by["ROAS"]=by.revenue/by.spend.replace(0,pd.NA)
left,right=st.columns(2)
left.plotly_chart(px.bar(by,x="channel",y=["spend","revenue"],barmode="group",title="Spend vs revenue by channel"),use_container_width=True)
right.plotly_chart(px.bar(by,x="channel",y="ROAS",color="channel",title="Return on ad spend"),use_container_width=True)
funnel=pd.DataFrame({"stage":["Impressions","Clicks","Conversions"],"count":[d.impressions.sum(),clicks,conversions]})
st.plotly_chart(px.funnel(funnel,x="count",y="stage",title="Campaign funnel"),use_container_width=True)
st.subheader("Channel scorecard")
st.dataframe(by.sort_values("ROAS",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Download campaign data",d.to_csv(index=False),"campaign_analysis.csv","text/csv")
