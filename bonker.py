import json
from urllib.parse import urljoin 

with open("bonker.json","r",encoding="utf-8") as f:
    data1 = json.load(f)

finaldata = []

baseUrl = "https://www.bonkerscorner.com/products/"

for i in data1.get("products"):
    handle = i.get("handle")

    variants = []
    variantsValue = []

    for variant in i.get("variants"):
        # option values
        variants.append(
            variant.get("public_title")
            )

        # variant details + URL
        variant_id = variant.get("id")
        variant_url = f"{baseUrl}{handle}?variant={variant_id}"

        variantsValue.append({
            "size": variant.get("public_title"),
            "variantId": variant_id,
            "variantUrl": variant_url,
            "Price" : variant.get("price")/100
        })

    finaldata.append({
        "ProductName": " ".join(handle.split("-")),
        "vendor": i.get("vendor").split(" ")[0],
        "productUrl": urljoin(baseUrl, handle),
        "price": i.get("variants")[0].get("price") / 100,
        "variantCount": len(i.get("variants", [])),
        "variantOption": {
            "operationSize" : "size",
            "value" : variants},
        "variants": variantsValue
    })

print(finaldata)


with open("finaljson.json","w",encoding="utf-8") as f:
     json.dump(finaldata,f,ensure_ascii=False)
