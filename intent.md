# Intent — SlideFactory

> Changed only on the user's confirmation: propose the change, write it after the user agrees, and quote the
> confirming words in the commit. A question is not a confirmation; the agent's own choices never stand under the
> user's name or words. Purpose: every agent reasons from this file (owner: Forge `framework/intent-tree.md` §Intent update).

## Vision

SlideFactory liefert ausschließlich die Slide-Technik für die gemeinsame Arbeit von Mensch und AI-Agent an hochwertigen HTML-Präsentationen: wiederverwendbare Designs, einen eingebetteten Editor, verlässliche Dateihandoffs und einfache Aktualisierungen bestehender Präsentationen. Die Präsentation ist dabei selbst eine Arbeitsfläche. Die Technik erhält Rückmeldungen und direkte Eingriffe des Nutzers so, dass ein Agent außerhalb dieses Technikprojekts gezielt auf dem aktuellen Stand weiterarbeiten kann.

## Done

Die Zusammenarbeit funktioniert verlässlich für unterschiedliche Präsentationen: Der Nutzer kann seine Vorstellungen einfach einbringen und selbst am Ergebnis arbeiten; der Agent kann auf diesem Stand gezielt weiterarbeiten. Kleine Änderungen werden schnell verarbeitet, bereits geleistete Arbeit bleibt erhalten und wiederverwendbare Grundlagen erleichtern neue Vorhaben.

Die Technik ermöglicht hochwertige Gestaltung und Visualisierung, ohne die inhaltliche Arbeit am jeweiligen Deck zu übernehmen. Wiederverwendung erhält die Freiheit, individuelle Folienaufbauten und Diagramme zu entwickeln. Die technische Lösung kann aus den Erfahrungen ihrer Nutzung schrittweise wachsen und reifen.

## Non-Goals

In Scope ist ausschließlich die Technik zum Erstellen, Bearbeiten, Präsentieren und Weiterentwickeln von HTML-Präsentationen. Inhaltliche Slide-Arbeit ist nicht in Scope: Inhalte recherchieren oder verfassen, Argumentation und Storyline entwickeln, fachliche Diagramme konzipieren und Beratungsaufträge bearbeiten. Auch Quellenrecherche, Storyline-Methodik und Strawman-Vorgehen gehören nicht zum Produktumfang. Diese Arbeit findet in den jeweiligen Auftragsprojekten außerhalb dieses Repositorys statt und kann dort SlideFactory als technischen Baustein nutzen.

Die Funktionen früherer Prototypen bilden keinen abgeschlossenen Anforderungskatalog. Ein bestimmter Editor, Technologie-Stack oder eine feste Auswahl an Templates ist kein Selbstzweck.

## Context

Forge workflows: software

SlideFactory ist aus der Arbeit an realen Beratungspräsentationen entstanden. Private Referenzdecks, deren Inhalte, Fonts und Bilder liegen außerhalb dieses Repositorys; Tests arbeiten ausschließlich mit synthetischen Fixtures.
