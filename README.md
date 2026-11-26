# Wiskunde_3

# Concept
Een beetje zoals EES: parser die heel basic scripts kan verwerken
=> in tegenstelling tot EES wel ingebouwde formules + context

# Uitvoering
## Wiskundige achtergrond
1. Equation solver
	- Exacte solver (wanneer geactiveerd?)
	- Benadermachine (veel instellingen)
2. Formules
	- Vergelijking (geen tabellen voorlopig?)
	- Aannames => voorwaarden (lastig?)
	- Niet grootheden in het algemeen, wel instanties van grootheden -> T1 en T2 bijvoorbeeld
	- Is een volledige formule zo gedefinieerd?
3. Eenheden
	- Verschillende eenhedenstelsels: intern werken in 7 basiseenheden om alles te definiëren (LOF eenheden, handig om dimensionele vergelijkingen te doen)
	- Voorkeurseenheid voor elke grootheid (voor de in/output)
4. Grootheden
	- Gekoppeld aan eenheid
	- Metadata (eenheid, symbool, naam, omschrijving, ...)
5. Waarden (tabellen)
	- Naam
	- Grootheid
	- Waarde
6. Grapher
	- Functies in twee veranderlijken tekenen => tabellen
	- Logaritmische / lineaire assen

## Programmeren
### Klassen
#### Eenheden
- Representatie in 7 basiseenheden: s, m, kg, A, K, mol, cd: tuple
- Vermenigvuldigen: alle exponenten optellen
- Delen: exponenten (1) min exponenten (2)
- Optellen / aftrekken: kijken of de exponenten overeenkomen en anders TypeError (kJ vs m bijvoorbeeld)
- Machten: kijken of het tweede dimensieloos is, eerste exponenten maal de waarde -> waarde nodig? => macht enkel gedefinieerd tussen eenheid en waarde, verder afhandelen in waarde-klasse
=> eenhedentabel om best passende representatie te vinden?
#### Grootheden
- Gekoppeld aan eenheid
- Metadata
#### Waarden
- Kommagetal
- Beduidende cijfers (later fout?)
- Grootheid
- Eenheid
- Operatoren (rekenen ook de eenheden uit)
