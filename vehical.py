import openpyxl
import pandas
import duckdb
import matplotlib.pyplot as plimpor


vehicle=pandas.read_excel(r"C:\Users\sunil\OneDrive\Desktop\exponent\Vehicle Sales data\Vehicle Sales Data.xlsx")
print(vehicle.columns)

# 1)"Which company had the highest export sales in May 2012?"
# g=duckdb.query("select SIAMCompanyCode,ExportSale,month,year from vehicle where Month='MAY' and Year=2012 order by ExportSale desc").df()
# print(g)
# a=g["SIAMCompanyCode"].to_numpy()
# b=g["ExportSale"].to_numpy()
# x=np.array(a)
# y=np.array(b)
# plt.xlabel("SIAMCompanyCode",size=10)
# plt.ylabel("Exportsale",size=10)
# plt.plot(x,y,"o")
# plt.show()

# df1=duckdb.query("select SIAMCompanyCode,ExportSale,Month,Year from vehicle where Month='MAY' and Year=2012 order by ExportSale desc limit 5").df()
# print(df1)
#
# a=df1["SIAMCompanyCode"].to_numpy()
# b=df1["ExportSale"].to_numpy()
# x=np.array(a)
# y=np.array(b)
# plt.xlabel("SIAMCompanyCode",size=10,color='Red',loc='right')
# plt.ylabel("ExportSale",size=10,color="Red",loc="top")
# plt.title("SIAMCompanyCode vs ExportSale",size=15,color='Blue',loc="center")
# plt.bar(x,y)
# plt.show()

# 2)"What is the total production quantity of petrol-driven passenger cars (PVPC category) for November 2012?"
df2=duckdb.query("select sum(ProductionQty),Category from vehicle where Category='PVPC' and Month='NOV' and Year='2012'group by Category").df()
print(df2)
# a=df2["Category"].to_numpy()
# b=df2["sum(ProductionQty)"].to_numpy()
# x=np.array(a)
# y=np.array(b)
# plt.xlabel("Category",size=10,color='Red',loc='right')
# plt.ylabel("sum(ProductionQty)",size=10,color="Red",loc="top")
# plt.title("Category vs Product",size=15,color='Blue',loc="center")
# plt.plot(x,y,"o")
# plt.show()

# 3)"Among SUVs in the UV3 segment, which model had the highest domestic sales in May 2012?
# df3=duckdb.query("select DomesticSale,SIAMSegment1,SIAMSegment2,OEMModelName,Month,Year from vehicle where Month='MAY' and Year=2012 and SIAMSegment1='SUV'and SIAMSegment2='UV3' order by DomesticSale desc limit 2").df()
# print(df3)
# a=df3["DomesticSale"].to_numpy()
# b=df3["SIAMSegment1"].to_numpy()
# x=np.array(a)
# y=np.array(b)
# plt.xlabel("DomesticSale",size=10,color='Red',loc='right')
# plt.ylabel("SIAMSegment1",size=10,color="Red",loc="top")
# plt.title("Category vs Product",size=15,color='Blue',loc="center")
# plt.plot(x,y,"o")
# plt.show()
#4)Can you provide the percentage change in production quantity for the OUTLANDER model between May 2012 and November 2012?
# k=duckdb.query("select ")

# 5)"What was the total production quantity of all vehicles in the month of May 2012?"
# df4=duckdb.query("select sum(ProductionQty),OEMModelName from vehicle  where Month='MAY' and Year=2012 group by OEMModelName order by OEMModelName desc limit 5").df()
# print(df4)
# a=df4["OEMModelName"].to_numpy()
# b=df4["sum(ProductionQty)"].to_numpy()
# x=np.array(a)
# y=np.array(b)
# plt.xlabel("OEMModelNamee",size=10,color='Red',loc='right')
# plt.ylabel("sum(ProductionQty)",size=10,color="Red",loc="top")
# plt.title("Category vs Product",size=15,color='Blue',loc="center")
# plt.bar(x,y)
# plt.show()


# 6.Compare Category name wise sales.
# df5=duckdb.query("select sum(DomesticSale),sum(ExportSale),Category from vehicle group by Category order by sum(DomesticSale) desc limit 3").df()
# print(df5)
# a=df5["Category"].to_numpy()
# b=df5["sum(DomesticSale)"].to_numpy()
# x=np.array(a)
# y=np.array(b)
# plt.xlabel("Category",size=10,color='Red',loc='right')
# plt.ylabel("sum(DomesticSale)",size=10,color="Red",loc="top")
# plt.title("Category vs Product",size=15,color='Blue',loc="center")
# plt.bar(x,y)
# plt.show()


# 7.Which SIAM Company Code sales is lowest and highest.
# df6=duckdb.query("select SIAMCompanyCode,sum(DomesticSale) as lowestsale from vehicle group by SIAMCompanyCode order by lowestsale asc limit 5").df()
# print(df6)
# a=df6["SIAMCompanyCode"].to_numpy()
# b=df6["lowestsale"].to_numpy()
# x=np.array(a)
# y=np.array(b)
# plt.xlabel("SIAMCompanyCode",size=10,color='Red',loc='right')
# plt.ylabel("lowestsale",size=10,color="Red",loc="top")
# plt.title("Category vs Product",size=15,color='Blue',loc="center")
# plt.bar(x,y)
# plt.show()

# df7=duckdb.query("select SIAMCompanyCode,sum(DomesticSale) as highestsale from vehicle group by SIAMCompanyCode order by highestsale desc limit 5").df()
# print(df7)
# a=df7["SIAMCompanyCode"].to_numpy()
# b=df7["highestsale"].to_numpy()
# x=np.array(a)
# y=np.array(b)
# plt.xlabel("SIAMCompanyCode",size=10,color='Red',loc='right')
# plt.ylabel("highestsale",size=10,color="Red",loc="top")
# plt.title("Category vs Product",size=15,color='Blue',loc="center")
# plt.bar(x,y)
# plt.show()


# 8.Let me know yearly domestic sale, export sales & production qty.
# h=duckdb.query("select Year,sum(DomesticSale),sum(ProductionQty),sum(ExportSale) from vehicle group by Year")
# print(h)
#
# h=duckdb.query("select Year,count(DomesticSale),count(ProductionQty),count(ExportSale) from vehicle group by Year")
# print(h)

# 9.Let me know SIAM Fuel total vehicle counts.
# i=duckdb.query("select count(VehicleCode),SIAMFuel from vehicle group by SIAMFuel")
# print(i)

# 10.Give me Comparison of domestic sales Month wise (Yearly) like Nov-19 2lac, Nov-20 5 lac, Nov-21 6lac, etc. Same follow this for export sales & production qty.4.

# j=duckdb.query("select count(ProductionQty),count(DomesticSale),count(ExportSale),Month,Year from vehicle group by Month,Year")
# print(j)