import json
from urllib.parse import urljoin 

with open("bonker.json","r",encoding="utf-8") as f:
    data1 = json.load(f)

finaldata = []

baseUrl = "https://www.bonkerscorner.com/products/"
product = data1.get("products")
count = 0
for i in data1.get("products"):
    pu = i.get("handle")
    variants=[]
    variantsValue=[]
    for variant in i.get("variants"):
        variants.append({
            "optionName":"size",
            "optionValues":variant.get("public_title")})
        variantsValue.append(
            "size" : i.get("public_title"),
            "varientId" : i.get("id")
        )


    finaldata.append({
     "ProductName" : " ".join(i.get("handle").split("-")),
     "vendor" : i.get("vendor").split(" ")[0],
     "productUrl" : urljoin(baseUrl,pu),
     "price" : i.get("variants")[0].get("price")/100,
     "variantCount": len(i.get("variants", [])),
     "variantOption" : variants
     "variants" : 
     
     
    })
    
print(finaldata)
# print(product)


# for item in card.get("groupedCard").get("cardGroupMap").get("DISH").get("cards"):



# for data in finalobject:
#     insert_data(data)