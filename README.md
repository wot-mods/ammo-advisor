# Ammo Advisor

![Ammo Advisor](screenshots/mod-publication/cover-image.png)

<details open>
<summary>Deutsch</summary>

## Installation

1. Schließ World of Tanks.
2. Lade die neueste `ammo-advisor.<Version>.wotmod` von der [Releases-Seite](https://github.com/wot-mods/ammo-advisor/releases) herunter und kopier sie nach `World_of_Tanks\mods\<Spielversion>\`. Das ist der Ordner mit der Nummer deiner Spielversion.
3. Starte das Spiel. In der Garage meldet sich der Mod kurz, dann weißt du, dass er läuft. Passt deine Spielversion nicht, bleibt er aus.

Update: Ersetz die alte `.wotmod` durch die neue. Soll er wieder weg? Lösch einfach die `.wotmod`. Deine gezählten Gefechte und Einstellungen liegen in `World_of_Tanks\mods\configs\ammo-advisor\`, den Ordner kannst du mitlöschen.

## Beschreibung

Schluss mit geratener Beladung: Der Mod zählt mit, wie viele Granaten jeder Sorte du pro Gefecht wirklich verschießt, und schlägt dir in der Garage eine Beladung vor, die passt.

Zum Mod gibt es ein [kurzes Video auf YouTube](https://youtu.be/odd_MTyIZ60).

**Im Gefecht** (Zufallsgefecht und Mapbox)

- Zählt je Fahrzeug, wie viele Granaten jeder Sorte du verschießt und ob eine Sorte leer geworden ist
- Zeigt im Gefecht nichts an und greift in nichts ein
- Wiederholungen, Trainingsraum und andere Modi zählen nicht

**In der Garage**

- Eine kompakte Leiste neben deinem Panzer: je Sorte der Vorschlag, ein Pfeil zeigt dir, ob du mehr oder weniger laden solltest
- Ein Klick klappt die Card auf: je Sorte Vorschlag, Änderung zu deiner Beladung und der Bedarf je Gefecht (Schnitt, was in 9 von 10 gezählten Gefechten gereicht hätte, wie oft die Sorte leer war)
- Der Vorschlag ist eine Schätzung aus deinen gezählten Gefechten: Je Sorte hätte er in 9 von 10 davon gereicht, und er füllt alle Plätze. Ist dafür zu wenig Platz, sagt dir die Card das.
- Ab dem zweiten Gefecht mit deiner Kanone gibt es einen Vorschlag, und jedes weitere gezählte Gefecht aktualisiert ihn. Mehr Gefechte geben dem Mod mehr Daten, garantieren aber nicht, dass jeder neue Vorschlag genauer ist. Eine andere Kanone am selben Fahrzeug zählt getrennt.
- Ab 20 Gefechten bekommst du nach dem Gefecht eine Meldung, wenn sich ein Wechsel lohnt (3 Granaten oder mehr Unterschied bei einer Sorte). Denselben Vorschlag meldet er nicht zweimal hintereinander.
- Deine Beladung änderst du selbst: Der Mod kauft nichts und ändert nichts.

**Einstellungen** (Zahnrad in der Card)

- Transparenz von 0 bis 70 %
- Design „Klassik“ mit Schriften und Farben des Spiels oder „Modern“
- Gefechte je Fahrzeug: 50, 100, 300 oder 600. So viele behält der Mod je Fahrzeug, das älteste fällt heraus.
- Alles zurücksetzen, mit Rückfrage. Die Zahl der Gefechte je Fahrzeug bleibt dabei.

Der Info-Knopf zeigt dir die Hilfe und den Ordner, in dem deine Daten liegen.

**Bedienung**

- Ein Klick auf die Leiste klappt die Card auf, der Griff unten klappt sie wieder zu.
- Strg-Taste halten und die Anzeige mit der linken Maustaste ziehen.
- Der Mod belegt keine Taste.

**Deine Daten**

Gezählte Gefechte und Einstellungen speichert der Mod in `mods\configs\ammo-advisor\` (`history.json` und `display.json`). Darin steht nur, welche Granaten in welchem Fahrzeug geladen und verschossen wurden, keine Kontodaten. Ins Netz geht der Mod nicht. Spielen mehrere Konten am selben Rechner dasselbe Fahrzeug, zählen ihre Gefechte zusammen.

Die Anzeige spricht Deutsch oder Englisch, je nach Sprache deines Spiels. Schrift des Designs „Modern“: Inter (SIL Open Font License 1.1).

## Screenshots

| Klassik | Modern |
|:---:|:---:|
| **Leiste**<br>![Die Leiste im Design „Klassik“](screenshots/mod-publication/classic-theme_compact.png) | **Leiste**<br>![Die Leiste im Design „Modern“](screenshots/mod-publication/modern-theme_compact.png) |
| **Card, aufgeklappt**<br>![Die Card im Design „Klassik“, aufgeklappt](screenshots/mod-publication/classic-theme_expanded.png) | **Card, aufgeklappt**<br>![Die Card im Design „Modern“, aufgeklappt](screenshots/mod-publication/modern-theme_expanded.png) |
| **Einstellungen**<br>![Die Einstellungen im Design „Klassik“](screenshots/mod-publication/classic-theme_settings.png) | **Einstellungen**<br>![Die Einstellungen im Design „Modern“](screenshots/mod-publication/modern-theme_settings.png) |

</details>

<details>
<summary>English</summary>

## Installation

1. Close World of Tanks.
2. Download the newest `ammo-advisor.<version>.wotmod` from the [releases page](https://github.com/wot-mods/ammo-advisor/releases) and copy it into `World_of_Tanks\mods\<game version>\`. That's the folder named after your game version.
3. Start the game. The mod says hi with a short message in the garage, so you know it's running. If your game version doesn't match, it stays off.

Update: swap the old `.wotmod` for the new one. Want it gone? Just delete the `.wotmod`. Your counted battles and settings live in `World_of_Tanks\mods\configs\ammo-advisor\`, you can delete that folder too.

## Description

No more guessing your ammo: the mod counts how many shells of each type you really fire per battle and suggests a loadout in the garage that fits.

There's a [short video on YouTube](https://youtu.be/odd_MTyIZ60) about the mod.

**In battle** (Random Battles and Mapbox)

- Counts per vehicle how many shells of each type you fire and whether a type ran out
- Shows nothing in battle and changes nothing
- Replays, the Training Room and other modes don't count

**In the garage**

- A compact strip next to your tank: the suggestion per shell type, an arrow tells you whether to load more or less
- A click opens the card: per type the suggestion, the change to your loadout and the demand per battle (average, what would have been enough in 9 out of 10 recorded battles, how often the type ran out)
- The suggestion is an estimate based on your recorded battles: per type, it would have been enough in 9 out of 10 of them, and it fills every slot. If there isn't enough room for that, the card tells you.
- You get a suggestion from your second battle with that gun, and every further recorded battle updates it. More battles give the mod more data, but they don't guarantee that each new suggestion is more accurate. Another gun on the same vehicle counts separately.
- From 20 battles on you get a message after the battle when a change is worth it (3 shells or more difference in one type). The same suggestion never comes twice in a row.
- You change your loadout yourself: the mod buys nothing and changes nothing.

**Settings** (gear in the card)

- Transparency from 0 to 70 %
- Theme "Classic" with the game's fonts and colours, or "Modern"
- Battles per vehicle: 50, 100, 300 or 600. That's how many the mod keeps per vehicle, the oldest one drops out.
- Reset all, it asks first. The number of battles per vehicle stays.

The info button shows you the help and the folder where your data lives.

**Controls**

- A click on the strip opens the card, the handle at the bottom folds it again.
- Hold Ctrl and drag the display with the left mouse button.
- The mod uses no keys.

**Your data**

The mod saves counted battles and settings in `mods\configs\ammo-advisor\` (`history.json` and `display.json`). They only hold which shells were loaded and fired in which vehicle, no account data. The mod never goes online. If several accounts on the same PC play the same vehicle, their battles count together.

The display speaks English or German, depending on your game's language. Font of the theme "Modern": Inter (SIL Open Font License 1.1).

## Screenshots

| Classic | Modern |
|:---:|:---:|
| **Strip**<br>![The strip in the theme "Classic"](screenshots/mod-publication/classic-theme_compact.png) | **Strip**<br>![The strip in the theme "Modern"](screenshots/mod-publication/modern-theme_compact.png) |
| **Card, open**<br>![The card in the theme "Classic", open](screenshots/mod-publication/classic-theme_expanded.png) | **Card, open**<br>![The card in the theme "Modern", open](screenshots/mod-publication/modern-theme_expanded.png) |
| **Settings**<br>![The settings in the theme "Classic"](screenshots/mod-publication/classic-theme_settings.png) | **Settings**<br>![The settings in the theme "Modern"](screenshots/mod-publication/modern-theme_settings.png) |

</details>

<details>
<summary>Русский</summary>

## Установка

1. Закрой World of Tanks.
2. Скачай самый новый файл `ammo-advisor.<версия>.wotmod` со [страницы релизов](https://github.com/wot-mods/ammo-advisor/releases) и скопируй его в папку `World_of_Tanks\mods\<версия игры>\`. Это папка с номером твоей версии игры.
3. Запусти игру. В ангаре появится короткое сообщение от мода: значит, он работает. Если версия игры не подходит, мод не включится.

Обновление: замени старый файл `.wotmod` новым. Хочешь убрать мод? Просто удали файл `.wotmod`. Посчитанные бои и настройки лежат в папке `World_of_Tanks\mods\configs\ammo-advisor\`, её тоже можешь удалить.

## Описание

Хватит заряжаться наугад: мод считает, сколько снарядов каждого типа ты на самом деле тратишь за бой, и предлагает в ангаре загрузку, которая подходит.

О моде есть [короткое видео на YouTube](https://youtu.be/odd_MTyIZ60).

**В бою** (случайные бои и Mapbox)

- Считает для каждой машины, сколько снарядов каждого типа ты выпустил и закончился ли какой-то тип
- В бою ничего не показывает и ни во что не вмешивается
- Реплеи, тренировочная комната и другие режимы не считаются

**В ангаре**

- Компактная полоска рядом с танком: предложение для каждого типа снарядов, стрелка подскажет, брать больше или меньше
- Щелчок разворачивает карточку: для каждого типа предложение, разница с твоей загрузкой и расход за бой (среднее, сколько хватило бы в 9 из 10 записанных боёв, сколько раз тип заканчивался)
- Предложение — это оценка по твоим записанным боям: для каждого типа его хватило бы в 9 из 10 этих боёв, и оно заполняет все места. Если места для этого не хватает, карточка тебе об этом скажет.
- Предложение появляется со второго боя с этим орудием, и каждый следующий записанный бой его обновляет. Чем больше боёв, тем больше данных у мода, но это не гарантирует, что каждое новое предложение будет точнее. Другое орудие на той же машине считается отдельно.
- С 20 боёв после боя приходит сообщение, если менять загрузку стоит (разница от 3 снарядов в одном типе). Одно и то же предложение не приходит дважды подряд.
- Загрузку меняешь ты сам: мод ничего не покупает и ничего не меняет.

**Настройки** (шестерёнка в карточке)

- Прозрачность от 0 до 70 %
- Тема «Классика» со шрифтами и цветами игры или «Модерн»
- Боёв на машину: 50, 100, 300 или 600. Столько боёв мод хранит для каждой машины, самый старый выпадает.
- Сбросить всё, с подтверждением. Число боёв на машину при этом остаётся.

Кнопка «i» покажет тебе справку и папку, где лежат твои данные.

**Управление**

- Щелчок по полоске разворачивает карточку, ручка внизу снова её сворачивает.
- Удерживай Ctrl и тащи панель левой кнопкой мыши.
- Мод не занимает ни одной клавиши.

**Твои данные**

Посчитанные бои и настройки мод сохраняет в `mods\configs\ammo-advisor\` (`history.json` и `display.json`). Там только то, какие снаряды были загружены и выпущены на какой машине, никаких данных аккаунта. В интернет мод не выходит. Если на одном компьютере несколько аккаунтов играют на одной и той же машине, их бои считаются вместе.

Панель говорит по-английски или по-немецки, в зависимости от языка игры. Шрифт темы «Модерн»: Inter (SIL Open Font License 1.1).

## Скриншоты

| Классика | Модерн |
|:---:|:---:|
| **Полоска**<br>![Полоска в теме «Классика»](screenshots/mod-publication/classic-theme_compact.png) | **Полоска**<br>![Полоска в теме «Модерн»](screenshots/mod-publication/modern-theme_compact.png) |
| **Карточка, развёрнута**<br>![Карточка в теме «Классика», развёрнута](screenshots/mod-publication/classic-theme_expanded.png) | **Карточка, развёрнута**<br>![Карточка в теме «Модерн», развёрнута](screenshots/mod-publication/modern-theme_expanded.png) |
| **Настройки**<br>![Настройки в теме «Классика»](screenshots/mod-publication/classic-theme_settings.png) | **Настройки**<br>![Настройки в теме «Модерн»](screenshots/mod-publication/modern-theme_settings.png) |

</details>
