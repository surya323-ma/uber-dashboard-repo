import pandas as pd, json
d=pd.read_excel('../data/uber.xlsx',sheet_name='Sheet1')
d['Date']=pd.to_datetime(d['Date']); d['M']=d['Date'].dt.to_period('M').astype(str)
d['H']=pd.to_datetime(d['Time'].astype(str),format='%H:%M:%S').dt.hour
c=d[d['Booking Status']=='Completed']
o={}
o['kpi']=dict(total=len(d),completed=len(c),cust_cancel=int((d['Booking Status']=='Cancelled by Customer').sum()),drv_cancel=int((d['Booking Status']=='Cancelled by Driver').sum()),nodrv=int((d['Booking Status']=='No Driver Found').sum()),incomplete=int((d['Booking Status']=='Incomplete').sum()),revenue=float(c['Booking Value'].sum()),avg_val=float(c['Booking Value'].mean()),avg_dist=float(c['Ride Distance'].mean()),drat=float(c['Driver Ratings'].mean()),crat=float(c['Customer Rating'].mean()),start=str(d.Date.min().date()),end=str(d.Date.max().date()))
o['status']=d['Booking Status'].value_counts().to_dict()
m=d.groupby('M').agg(b=('Booking ID','count')).join(c.groupby('M').agg(r=('Booking Value','sum'),ok=('Booking ID','count')))
o['month']=dict(l=list(m.index),b=m.b.tolist(),r=m.r.round().tolist(),ok=m.ok.tolist())
v=d.groupby('Vehicle Type').size().to_frame('b').join(c.groupby('Vehicle Type').agg(r=('Booking Value','sum'),ok=('Booking ID','count'),av=('Booking Value','mean'),rt=('Customer Rating','mean')))
v['sr']=v.ok/v.b*100; v=v.sort_values('r',ascending=False)
o['veh']={k:v[k].round(2).tolist() for k in v.columns}; o['veh']['l']=list(v.index)
h=d.groupby('H').size(); o['hour']=dict(l=h.index.tolist(),b=h.tolist())
o['dow']=d.groupby(d.Date.dt.day_name()).size().reindex(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']).tolist()
o['pay']=c['Payment Method'].value_counts().to_dict()
o['pick']=d['Pickup Location'].value_counts().head(8).to_dict()
o['drop']=d['Drop Location'].value_counts().head(8).to_dict()
o['cc']=d['Reason for cancelling by Customer'].value_counts().head(5).to_dict()
o['dc']=d['Driver Cancellation Reason'].value_counts().head(5).to_dict()
o['inc']=d['Incomplete Rides Reason'].value_counts().to_dict()
json.dump(o,open('insights.json','w'),default=float)
print(json.dumps(o,default=float)[:3500])
print(d.isna().mean().round(2).to_dict())
