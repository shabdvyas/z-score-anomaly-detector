"""Z-score anomaly detector."""
import statistics
def zscores(data):
    mu=statistics.mean(data); sd=statistics.pstdev(data) or 1
    return [(x,round((x-mu)/sd,2)) for x in data]
def anomalies(data,threshold=2.0):
    return [(i,x,z) for i,(x,z) in enumerate(zscores(data)) if abs(z)>=threshold]
def iqr_outliers(data):
    q=statistics.quantiles(data,n=4); lo,hi=q[0]-1.5*(q[2]-q[0]),q[2]+1.5*(q[2]-q[0])
    return [x for x in data if x<lo or x>hi],(round(lo,1),round(hi,1))
def demo():
    temps=[31,32,30,33,31,32,45,31,30,32,18,31]
    print("Data:",temps)
    print("Z anomalies:",anomalies(temps,1.8))
    out,fence=iqr_outliers(temps); print("IQR outliers:",out,"fences:",fence)
    print("Mean",round(statistics.mean(temps),2),"stdev",round(statistics.pstdev(temps),2))
if __name__=="__main__": demo()
