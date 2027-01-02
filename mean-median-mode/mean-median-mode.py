def mean_median_mode(x):
    n=len(x)
    mean=sum(x)/n
    arr=sorted(x)
    if n%2==0:
        median=(arr[n//2-1]+arr[n//2])/2
    else:
        median=arr[n//2]
    freq={}
    for i in x:
        freq[i]=freq.get(i,0)+1
    max_freq=max(freq.values())
    mode=min(i for i in freq if freq[i]==max_freq)
    return {"mean":float(mean),"median":float(median),"mode":float(mode)}