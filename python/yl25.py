thisdic = {
"eesnimi": "Rasmus",
"perekonnamimi": "Lek",
"sünniaasta": 2009,
"elukoht": "Tabasalu",
"lemmikMagustoit":"jäätis"
}
print(thisdic["elukoht"])
print(thisdic.get("elukoht"))
thisdic["lemmikMagustoit"] = "kook"
for x in thisdic:
    print(x)
for x in thisdic:
  print(thisdic[x])
if "isikukood" in thisdic:
   print("Isikukood on olemas")
else:
   print("Isikukood ei ole olemas")
print(len(thisdic))
thisdic["pikkus"] = "180cm"
del thisdic["sünniaasta"]