def emi(principal,annual_rate,years):
    r=annual_rate/12; n=years*12
    return principal*r*(1+r)**n/((1+r)**n-1)
def schedule(principal,annual_rate,years):
    r=annual_rate/12; pay=emi(principal,annual_rate,years); bal=principal; rows=[]
    for month in range(1,years*12+1):
        interest=bal*r; principal_paid=pay-interest; bal-=principal_paid
        if month%12==0: rows.append((month//12,pay*12,interest, max(bal,0)))
    return pay,rows
if __name__=="__main__":
    principal,rate=600_000,0.09
    for years in (3,5,7):
        pay,_=schedule(principal,rate,years)
        print(f"{years} yr: EMI Rs {pay:,.0f}/month, total interest Rs {pay*years*12-principal:,.0f}")
    pay,rows=schedule(principal,rate,5)
    for yr,paid,interest,bal in rows: print(f"  Year {yr}: paid Rs {paid:,.0f}, balance Rs {bal:,.0f}")
    income=420_000
    print(f"Annual debt service Rs {pay*12:,.0f} vs farm income Rs {income:,} -> coverage {income/(pay*12):.2f}x")
