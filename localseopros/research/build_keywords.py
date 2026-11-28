# Builds research/keywords.csv from DataWise results (Australia, location 2036, en), pulled 28 Nov 2026.
# Every number below is copied from a DataWise tool result. Blank kd = DataWise returned no difficulty.
import csv

S = "datawise_keyword_research suggestions"
M = "datawise_keyword_metrics"

blocks = {
f"{S} 'local seo'": """
seo for local|880|24.47|2|commercial
local-seo|880|24.47|2|commercial
seo local|880|24.47|23|commercial
local seo optimization|880|24.47|69|commercial
local seo|880|24.47|2|commercial
local seo services|590|39.26|7|commercial
local seo in perth|480|22.26|15|commercial
local seo perth|480|22.26|0|commercial
perth local seo|480|22.26|0|commercial
melbourne local seo|390|0|0|commercial
local seo melbourne|390|0|0|commercial
local seo agencies|320|35.34|22|commercial
local seo agency|320|35.34|22|commercial
local seo companies|260|0|13|commercial
sydney local seo|260|0|0|commercial
local seo sydney|260|0|0|commercial
local seo specialist|260|0|7|commercial
local seo specialists|260|0|16|commercial
local seo near me|260|0|0|commercial
local seo company|260|0|14|commercial
local seo services near me|170|0|1|commercial
local seo experts|170|0|6|commercial
brisbane local seo|170|0|4|commercial
local seo agency melbourne|170|0|22|commercial
local seo expert|170|0|12|commercial
local seo brisbane|170|0|4|commercial
local seo consultant|140|0|14|commercial
local seo adelaide|140|88.98|0|commercial
local seo consulting|140|0|14|commercial
google business profile for local seo|140|0|20|commercial
local seo consultants|140|0|8|commercial
consultant seo local|140|0|0|commercial
local seo for businesses|110|46.69|2|commercial
local search seo services|110|0|10|commercial
dentist local seo|110|0|0|navigational
dental local seo|110|0|0|commercial
local dentist seo|110|0|0|commercial
local business seo|110|46.69|14|commercial
local seo for dentist|110|0|0|commercial
seo for local business|110|46.69|16|commercial
""",
f"{S} 'seo melbourne'": """
melbourne seo agency|1600|54.61|21|commercial
seo agency in melbourne|1600|54.61|21|commercial
melbourne seo agencies|1600|54.61|21|commercial
seo agencies melbourne|1600|54.61|21|commercial
seo agencies in melbourne|1600|54.61|21|commercial
seo agency melbourne|1600|54.61|21|commercial
seo-melbourne|1000|56.23|18|commercial
seo melbourne australia|1000|56.23|16|commercial
seo melbourne|1000|56.23|18|commercial
seo melbourne vic|1000|56.23|15|navigational
seo consultants melbourne|880|80.98|12|commercial
seo consultant in melbourne|880|80.98|17|commercial
seo consultant melbourne|880|80.98|17|commercial
seo consulting melbourne|880|80.98|17|commercial
melbourne seo consultant|880|80.98|17|commercial
seo company in melbourne|720|74.05|11|commercial
seo company melbourne|720|74.05|11|commercial
seo companies in melbourne|720|74.05|17|commercial
seo company melbourne australia|720|74.05|19|commercial
melbourne seo company|720|74.05|22|commercial
seo firm melbourne|720|74.05|11|commercial
seo companies melbourne|720|74.05|17|commercial
melbourne seo expert|480|70.67|39|commercial
seo expert in melbourne|480|70.67|39|commercial
seo experts melbourne|480|70.67|18|commercial
seo expert melbourne|480|70.67|87|commercial
seo experts in melbourne|480|70.67|39|commercial
melbourne seo experts|480|70.67|18|commercial
seo marketing melbourne|320|38.81|18|commercial
seo freelancer melbourne|320|25.57|16|commercial
seo service melbourne|320|42.95|18|commercial
melbourne seo|320|38.81|42|commercial
seo in melbourne|320|38.81|13|commercial
freelance seo melbourne|320|25.57|9|commercial
seo services melbourne|320|42.95|18|commercial
seo specialist melbourne|260|230.09|39|commercial
seo specialists melbourne|260|230.09|17|commercial
seo specialist in melbourne|260|230.09|18|commercial
""",
f"{S} 'google business profile'": """
business google profile|49500|13.63|78|navigational
google business profile|49500|13.63|78|navigational
google my business profile|49500|13.63|55|navigational
business profile google|49500|13.63|34|navigational
google profile business|49500|13.63|78|commercial
business profile on google|49500|13.63|78|navigational
google profile for business|49500|13.63|69|informational
google business profile manager|4400|44.72|69|navigational
google business profile creation|1600|4.58|39|informational
google business profile create|1600|4.58|27|informational
google business profile helpline|1300|50.9|27|navigational
google business profile help|1300|50.9|25|navigational
google business profile add|1000|0|39|commercial
google business profile login|1000|30.42|46|navigational
google business profile log in|1000|30.42|46|navigational
my google business profile|590|0|69|navigational
google business profile creator|390|0|77|commercial
google business profile optimization|390|9.83|34|commercial
my business profile google|320|16.6|54|navigational
create google profile for business|320|18.16|35|transactional
create google business profile|320|18.16|57|transactional
google business profile verified|260|0|9|navigational
google business profile verification|260|0|24|navigational
google business profile management|210|21.03|69|navigational
google business profile suspension|210|12.69||navigational
how to delete google business profile|210|17.61|6|informational
google business profile suspended|210|12.69|4|navigational
create a google business profile|170|16.71|39|transactional
create a google my business profile|170|16.71|41|informational
google business profile support|170|35.31|35|navigational
""",
f"{S} 'web design melbourne'": """
web design melbourne|1900|18.2|39|commercial
web design melbourne australia|1000|42.34|61|commercial
web design in melbourne|1000|42.34|39|commercial
melbourne web design|1000|42.34|22|commercial
web design company melbourne|390|81.82|23|commercial
web design agencies melbourne|390|31.29|90|commercial
web design agency in melbourne|390|31.29|90|commercial
melbourne web design company|390|81.82|39|commercial
web design companies in melbourne|390|81.82|16|commercial
corporate web design melbourne|390|81.82|93|commercial
web design agency melbourne|390|31.29|85|commercial
web design agencies in melbourne|390|31.29|90|commercial
melbourne web design agency|390|31.29|0|commercial
web design company in melbourne|390|81.82|16|commercial
web design companies in melbourne australia|390|81.82|23|commercial
melbourne web design companies|390|81.82|16|commercial
web design companies melbourne|390|81.82|16|commercial
web design melbourne small business|170|5.5|47|commercial
small business web design melbourne|170|5.5|39|commercial
web design small business melbourne|170|5.5|61|commercial
custom web design melbourne|90|18.93|90|commercial
affordable web design melbourne|90|22.28|5|commercial
ecommerce web design melbourne|90|0|27|commercial
web design services in melbourne|70|0|0|commercial
wordpress web design melbourne|70|0|35|commercial
web design services melbourne|70|0|0|commercial
web design melbourne prices|40|13.6|0|commercial
web design and development melbourne|30|0|98|commercial
best web design melbourne|30|0|0|commercial
we love design web design melbourne|30|0||navigational
""",
f"{S} 'ai seo'": """
ai and seo|1000|41.07|31|commercial
ai seo|1000|41.07|31|informational
ai for seo|1000|41.07|31|commercial
seo ai|1000|41.07|31|informational
ai in seo|1000|41.07|31|informational
surfer seo ai humanizer|390|0|0|navigational
ai seo agency|390|103.31|10|commercial
ai seo agencies|390|103.31|11|commercial
ai seo service|260|30.26|0|commercial
ai seo services|260|30.26|11|commercial
ai seo tool|140|48.92|29|commercial
ai seo tools|140|48.92|29|commercial
seo for ai|90|26.82|38|commercial
automated seo ai|70|33.69||commercial
ai seo optimization|70|85.31|0|commercial
auto seo ai|70|33.69|6|informational
ai seo agency melbourne|70|51.62||navigational
what is ai seo|50|4.3|17|informational
seo ai tool|40|21.3|29|commercial
seo ai tools|40|21.3|28|commercial
ai seo services melbourne|30|0||commercial
ai powered seo platform|30|0||commercial
ai tools for seo|30|32.97|29|commercial
ai tool for seo|30|32.97|29|commercial
ai powered seo tools|30|0||commercial
ai seo platform|30|0||commercial
ai seo consultant|30|0||commercial
what is ai seo called|30|0||informational
semrush ai seo|30|78.3||informational
ai seo audit|30|24.87||commercial
""",
f"{S} 'seo cost'": """
seo cost|320|15.94|0|commercial
cost of seo optimization|320|15.94|17|commercial
seo marketing cost|320|15.94|0|commercial
cost seo|320|15.94|0|commercial
cost of seo marketing|320|15.94|0|commercial
seo optimization cost|320|15.94|17|commercial
cost for seo|320|15.94|0|commercial
cost for seo optimization|320|15.94|18|commercial
cost of seo|320|15.94|0|commercial
seo services low cost|140|28.12|19|commercial
low cost seo services|140|28.12|29|commercial
low cost seo service|140|28.12|25|commercial
seo cost australia|140|0|0|commercial
seo low cost|110|47.02|19|commercial
seo packages cost|110|32.37|0|commercial
cost for seo services|70|17.5|15|commercial
cost of seo services|70|17.5|15|commercial
seo services cost|70|17.5|4|commercial
seo service cost|70|17.5|2|commercial
seo how much does it cost|50|5.9|14|informational
how much does it cost to do seo|50|5.9|14|informational
how much does an seo cost|50|5.9||commercial
how much does it cost for seo|50|5.9|6|informational
how much does seo marketing cost|50|5.9|10|informational
how much does seo optimization cost|50|5.9|14|informational
""",
f"{S} 'seo audit'": """
audit seo|480|12.95|69|informational
seo audit|480|12.95|77|commercial
seo free audit|210|5.88|52|commercial
seo audit for free|210|5.88|52|commercial
audit seo free|210|5.88|69|commercial
free audit seo|210|5.88|69|commercial
free seo audit|210|5.88|52|commercial
seo audit free|210|5.88|69|commercial
seo tool audit|170|8.37|70|commercial
seo tools audit|170|8.37|69|commercial
seo audit sites|170|14.6|78|commercial
audit seo tool|170|8.37|70|commercial
audit website for seo|170|14.6|69|commercial
seo page audit|170|14.6|75|commercial
seo audit for websites|170|14.6|69|commercial
audit seo website|170|14.6|69|commercial
website audit for seo|170|14.6|69|commercial
seo audit of website|170|14.6|69|commercial
site audit for seo|170|14.6|77|commercial
seo audit tool|170|8.37|77|commercial
seo audit websites|170|14.6|69|commercial
audit website seo|170|14.6|69|commercial
seo web audit|170|14.6|75|commercial
seo site audit|170|14.6|78|commercial
seo audit for website|170|14.6|69|commercial
""",
f"{S} 'small business seo'": """
seo service for small business|480|20.68|12|commercial
seo services for small business|480|20.68|12|commercial
small business seo services|480|20.68|12|commercial
seo companies for small business|480|20.68|5|commercial
seo company for small business|480|20.68|14|commercial
small business seo|390|21.94|16|commercial
seo marketing for small business|390|21.94|8|commercial
seo small business|390|21.94|15|commercial
small business seo marketing|390|21.94|3|commercial
seo optimization for small business|390|21.94|40|commercial
seo for small business|390|21.94|9|commercial
seo for a small business|390|21.94|16|commercial
seo and small business|390|21.94|16|commercial
seo package for small business|140|6.39|0|commercial
seo for small business packages|140|6.39|0|commercial
seo packages for small business|140|6.39|0|commercial
seo packages small business|140|6.39|0|commercial
small business seo packages|140|6.39|0|commercial
small business seo agency|140|0|0|commercial
small business seo company|140|0|6|commercial
small business seo companies|140|0|0|commercial
small business seo package|140|6.39|0|commercial
local seo for small business|90|0|5|commercial
small business local seo|90|0|15|commercial
local seo small business|90|0|10|commercial
""",
f"{S} 'website design cost'": """
cost for website design|260|9.61|8|commercial
website cost design|260|9.61|17|commercial
design website cost|260|9.61|4|commercial
cost of a website design|260|9.61|14|commercial
cost of website design|260|9.61|8|commercial
website design cost|260|9.61|17|commercial
website design and cost|260|9.61|17|commercial
design a website cost|260|9.61|17|commercial
website design cost in australia|90|7.67|6|commercial
cost of website design australia|90|7.67|0|commercial
website design cost australia|90|7.67|5|commercial
average cost of website design for small business australia|40|8.6||commercial
website design melbourne cost|40|13.6|1|commercial
website design cost melbourne|40|13.6|0|commercial
how much cost website design|30|8.33|13|informational
how much should a website design cost|30|8.33|26|informational
how much for a website design cost|30|8.33|13|informational
how much is website design cost|30|8.33||informational
how much does a website design cost|30|8.33|19|informational
how much should website design cost|30|8.33|26|informational
website design how much does it cost|30|8.45|0|commercial
average cost of website design|20|5.67||commercial
average cost for website design|20|5.67||commercial
website design cost average|20|5.67||commercial
typical website design cost|20|5.67||commercial
""",
f"{S} 'generative engine optimisation'": """
generative engine optimisation|140|21.9|44|informational
generative engine optimisation services|30|21.14||commercial
what is generative engine optimisation|20|0||informational
generative engine optimisation geo|20|37.13||commercial
generative engine optimisation course|10|0||commercial
generative ai engine optimisation|10|1.92||commercial
generative engine optimisation tools|10|0||commercial
generative engine optimisation agency|10|0||commercial
""",
f"{S} 'google maps seo'": """
seo maps google|50|28.12|9|informational
seo google maps|50|28.12|7|commercial
google maps seo|50|28.12|7|commercial
seo on google maps|50|28.12|19|commercial
seo for google maps|50|28.12|9|commercial
google maps for seo|50|28.12|11|commercial
google maps local seo|10|0||commercial
google maps seo experts|10|0||commercial
google maps and seo|10|0||informational
""",
f"{S} 'answer engine optimisation'": """
answer engine optimisation|70|46.06|49|informational
what is answer engine optimisation|10|0||informational
answer engine optimisation aeo|10|0||commercial
""",
f"{S} 'seo for tradies'": """
seo for tradies|260|18.82|0|commercial
seo agency for tradies|50|22.13|0|commercial
local seo for tradies|40|0|0|navigational
""",
M: """
what is local seo|50|3.86|0|informational
how much does local seo cost|10|0||informational
is local seo worth it|10|0||commercial
how to rank on google maps|10|0||informational
how to rank higher on google maps|10|0||informational
google maps ranking|20|11.44|42|informational
how to get chatgpt to recommend my business|0|0||
chatgpt seo|70|27.96|21|commercial
how to get more google reviews|70|10.28|0|informational
how to optimise google business profile|10|0||informational
google business profile optimisation|90|9.39|31|commercial
seo vs google ads|40|2.96|0|commercial
how long does seo take|30|0|38|informational
seo geelong|210|59.74|0|informational
local seo geelong|10|0||navigational
seo craigieburn|10|0||navigational
web design craigieburn|10|0|0|navigational
seo epping|10|0||informational
seo coburg|10|0|42|navigational
seo near me|1000|52.14|1|commercial
seo for plumbers|140|22.69|0|commercial
seo for electricians|140|10.5|0|commercial
seo for builders|40|0|0|commercial
website for tradies|1600|10.34|24|navigational
tradie website design|320|18.16|3|navigational
aeo|1900|9.16|6|informational
geo seo|320|31.13|35|informational
llm seo|70|40.56|12|commercial
ai search optimisation|110|35.81|14|commercial
chatgpt seo agency|20|0||commercial
seo consultant|1300|42.5|4|commercial
freelance seo|260|18.09|5|commercial
seo freelancer|260|18.09|8|commercial
how much does seo cost in australia|50|5.65|0|informational
seo packages australia|320|9.95|0|commercial
affordable seo melbourne|170|0|0|commercial
seo services|2900|53.33|50|commercial
seo agency|4400|38.15|20|commercial
website designer melbourne|590|44.84|61|commercial
small business website design|390|24.87|12|commercial
website redesign|260|12.3|19|commercial
website redesign melbourne|1900|18.2|39|commercial
why is my business not showing on google maps|20|18.25||informational
google business profile not showing|10|0||informational
seo for dentists|480|50.01|3|commercial
local seo checklist|30|0|16|informational
seo audit melbourne|20|0|0|commercial
seo sydney|2400|37.95|13|commercial
seo brisbane|2400|40.88|21|commercial
seo perth|2400|30.19|18|commercial
seo adelaide|1000|26.07|8|navigational
seo bendigo|40|0|0|informational
seo ballarat|50|0|0|commercial
""",
}

seen = {}
for source, text in blocks.items():
    for line in text.strip().splitlines():
        kw, vol, cpc, kd, intent = line.split("|")
        if kw in seen:
            continue
        seen[kw] = [kw, vol, cpc, kd, intent, source]

rows = sorted(seen.values(), key=lambda r: -int(r[1]))
with open("/home/claude/research/keywords.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["keyword", "volume", "cpc", "kd", "intent", "source"])
    w.writerows(rows)
print(len(rows), "keywords written")
