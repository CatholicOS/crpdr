# Roman Pontiffs

265 canonical IDs covering the 267 pontificates of the Holy See's [reference table of Roman Pontiffs](https://www.vatican.va/content/vatican/en/holy-father.html), from Peter to the reigning pope. One row per pontificate, in succession order: `N` is the succession number in the source table, so a pope with multiple pontificates (Benedict IX) repeats his ID. Dates are the source table's strings verbatim — the parsed forms are in [`data/pontiffs.json`](../data/pontiffs.json). Identifiers carry their Roman-numeral ordinal even where the `Papal name` label is bare (`rp:franciscus-i` — "Francis"): usage attaches "I" to a regnal name only once a later pope takes the same name, and identifiers, unlike labels, must not change when that happens — so the ordinal is minted from the start, `rp:petrus` being the sole exception. All IDs are drafts pending committee review ([schema proposal](../docs/schema-proposal.md)).

The `Secular name` column follows the source table's own logic: it is filled only when the pre-election name differs from the papal name — first at n. 56 (John II, born Mercurio, 533, the first pope to change his name) — and for every pope from the eleventh century onward, once taking a regnal name had become the custom and the column also records the family name. A blank therefore means the pope reigned under his own name, not that the name is unknown. Two popes born Pietro — John XIV (n. 136) and Sergius IV (n. 142) — changed their names out of reverence for the Apostle; no pope has ever taken the name Peter. Peter's own secular name, Simon (Mt 16:17; Jn 1:42), is an enrichment beyond the table, which leaves that cell blank — presumably because his renaming was Christ's act, not a regnal-name choice at election. `Country` is the ISO 3166-1 alpha-2 code of the modern country of the place of birth, mapped by the registry from the `Birth` string (blank where the cell names no mappable place or the modern attribution is contested — the mapping policy and per-record notes are in the schema proposal and in `data/pontiffs.json`).

| N | ID | Latin name | Papal name | Beginning of pontificate | End of pontificate | Secular name | Birth | Country |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `rp:petrus` | Petrus | Peter |  | 64 or 67 | Simon | Bethsaida of Galilee |  |
| 2 | `rp:linus-i` | Linus I | Linus | 68 | 79 |  | Tuscia | IT |
| 3 | `rp:anacletus-i` | Anacletus I | Anacletus or Cletus | 80 | 92 |  | Rome | IT |
| 4 | `rp:clemens-i` | Clemens I | Clement | 92 | 99 |  | Rome | IT |
| 5 | `rp:evaristus-i` | Evaristus I | Evaristus | 99 or 96 | 108 |  | Greece | GR |
| 6 | `rp:alexander-i` | Alexander I | Alexander I | 108 or 109 | 116 or 119 |  | Rome | IT |
| 7 | `rp:xystus-i` | Xystus I | Sixtus I | 117 or 119 | 126 or 128 |  | Rome | IT |
| 8 | `rp:telesphorus-i` | Telesphorus I | Telesphorus | 127 or 128 | 137 or 138 |  | Greece | GR |
| 9 | `rp:hyginus-i` | Hyginus I | Hyginus | 138 | 142 or 149 |  | Greece | GR |
| 10 | `rp:pius-i` | Pius I | Pius I | 142 or 146 | 157 or 161 |  | Aquileia | IT |
| 11 | `rp:anicetus-i` | Anicetus I | Anicetus | 150 or 157 | 153 or 168 |  | Emesa (Syria) | SY |
| 12 | `rp:soter-i` | Soter I | Soterus | 162 or 168 | 170 or 177 |  | Fondi | IT |
| 13 | `rp:eleutherius-i` | Eleutherius I | Eleutherius | 171 or 177 | 185 or 193 |  | Nicopolis (Epirus) | GR |
| 14 | `rp:victor-i` | Victor I | Victor I | 186 or 189 | 197 or 201 |  | Africa | TN |
| 15 | `rp:zephyrinus-i` | Zephyrinus I | Zephyrinus | 198 | 217 or 218 |  | Rome | IT |
| 16 | `rp:callistus-i` | Callistus I | Callistus I | 218 | 222 |  | Rome? | IT |
| 17 | `rp:urbanus-i` | Urbanus I | Urban I | 222 | 230 |  | Rome | IT |
| 18 | `rp:pontianus-i` | Pontianus I | Pontianus | 21.VII.230 | 28.IX.235 |  | Rome | IT |
| 19 | `rp:antherus-i` | Antherus I | Anterus | 21.XI.235 | 3.I.236 |  | Greece | GR |
| 20 | `rp:fabianus-i` | Fabianus I | Fabian | ... 236 | 20.I.250 |  | Rome | IT |
| 21 | `rp:cornelius-i` | Cornelius I | Cornelius | 6 or 13.III.251 | ... VI.253 |  | Rome | IT |
| 22 | `rp:lucius-i` | Lucius I | Lucius I | ... VI or VII.253 | 5.III.254 |  | Rome | IT |
| 23 | `rp:stephanus-i` | Stephanus I | Stephen I | 12.III.254 | 2.VIII.257 |  | Rome | IT |
| 24 | `rp:xystus-ii` | Xystus II | Sixtus II | 30.VIII.257 | 6.VIII.258 |  | Greece | GR |
| 25 | `rp:dionysius-i` | Dionysius I | Dionysius | 22.VII.259 | 26.XII.268 |  | Terranova da Sibari (Cosenza)? | IT |
| 26 | `rp:felix-i` | Felix I | Felix I | 5.I.269 | 30.XII.274 |  | Rome | IT |
| 27 | `rp:eutychianus-i` | Eutychianus I | Eutichianus | 4.I.275 | 7.XII.283 |  | Luni | IT |
| 28 | `rp:caius-i` | Caius I | Caius | 17.XII.283 | 22.IV.296 |  | Dalmatia | HR |
| 29 | `rp:marcellinus-i` | Marcellinus I | Marcellinus | 30.VI.296 | 25.X.304 |  | Rome | IT |
| 30 | `rp:marcellus-i` | Marcellus I | Marcellus I | 306 | 16.I.309 |  | Rome | IT |
| 31 | `rp:eusebius-i` | Eusebius I | Eusebius | 18.IV.309 | 17.VIII.309 |  | Greece | GR |
| 32 | `rp:miltiades-i` | Miltiades I | Miltiades or Melchiades | 2.VII.311 | 10.I.314 |  | Africa | TN |
| 33 | `rp:silvester-i` | Silvester I | Sylvester I | 31.I.314 | 31.XII.335 |  | Rome | IT |
| 34 | `rp:marcus-i` | Marcus I | Mark | 18.I.336 | 7.X.336 |  | Rome | IT |
| 35 | `rp:iulius-i` | Iulius I | Julius I | 6.II.337 | 12.IV.352 |  | Rome | IT |
| 36 | `rp:liberius-i` | Liberius I | Liberius | 17.V.352 | 24.IX.366 |  | Romano | IT |
| 37 | `rp:damasus-i` | Damasus I | Damasus I | 1.X.366 | 11.XII.384 |  | Rome | IT |
| 38 | `rp:siricius-i` | Siricius I | Siricius | 15 o 22 o 29.XII.384 | 26.XI.399 |  | Rome | IT |
| 39 | `rp:anastasius-i` | Anastasius I | Anastasius I | 27.XI.399 | 19.XII.401 |  | Rome | IT |
| 40 | `rp:innocentius-i` | Innocentius I | Innocent I | 22.XII.401 | 12.III.417 |  | Albano | IT |
| 41 | `rp:zosimus-i` | Zosimus I | Zosimus | 18.III.417 | 26.XII.418 |  | Greece | GR |
| 42 | `rp:bonifatius-i` | Bonifatius I | Boniface I | 28,29.XII.418 | 4.IX.422 |  | Rome | IT |
| 43 | `rp:caelestinus-i` | Caelestinus I | Celestine I | 10.IX.422 | 27.VII.432 |  | Campania | IT |
| 44 | `rp:xystus-iii` | Xystus III | Sixtus III | 31.VII.432 | 19.VIII.440 |  | Rome | IT |
| 45 | `rp:leo-i` | Leo I | Leo I | 29.IX.440 | 10.XI.461 |  | Tuscia | IT |
| 46 | `rp:hilarius-i` | Hilarius I | Hilarius | 19.XI.461 | 29.II.468 |  | Sardinia | IT |
| 47 | `rp:simplicius-i` | Simplicius I | Simplicius | 3.III.468 | 10.III.483 |  | Tivoli | IT |
| 48 | `rp:felix-iii` | Felix III | Felix III | 13.III.483 | 25.II o 1.III.492 |  | Rome | IT |
| 49 | `rp:gelasius-i` | Gelasius I | Gelasius I | 1.III.492 | 21.XI.496 |  | Africa | TN |
| 50 | `rp:anastasius-ii` | Anastasius II | Anastasius II | 24.XI.496 | 19.XI.498 |  | Rome | IT |
| 51 | `rp:symmachus-i` | Symmachus I | Symmachus | 22.XI.498 | 19.VII.514 |  | Sardinia | IT |
| 52 | `rp:hormisdas-i` | Hormisdas I | Hormisdas | 20.VII.514 | 6.VIII.523 |  | Frosinone | IT |
| 53 | `rp:ioannes-i` | Ioannes I | John I | 13.VIII.523 | 18.V.526 |  | Tuscia | IT |
| 54 | `rp:felix-iv` | Felix IV | Felix IV | 12.VII.526 | 20 or 22.IX.530 |  | Samnium | IT |
| 55 | `rp:bonifatius-ii` | Bonifatius II | Boniface II | 20 o 22.IX.530 | 17.X.532 |  | Rome | IT |
| 56 | `rp:ioannes-ii` | Ioannes II | John II | 31.XII.532, 2.I.533 | 8.V.535 | Mercurio | Rome | IT |
| 57 | `rp:agapitus-i` | Agapitus I | Agapetus I | 13.V.535 | 22.IV.536 |  | Rome | IT |
| 58 | `rp:silverius-i` | Silverius I | Silverius | 8.VI.536 | ... 537 |  | Frosinone | IT |
| 59 | `rp:vigilius-i` | Vigilius I | Vigilius | 29.III.537 | 7.VI.555 |  | Rome | IT |
| 60 | `rp:pelagius-i` | Pelagius I | Pelagius I | 16.IV.556 | 4.III.561 |  | Rome | IT |
| 61 | `rp:ioannes-iii` | Ioannes III | John III | 17.VII.561 | 13.VII.574 | Catalino | Rome | IT |
| 62 | `rp:benedictus-i` | Benedictus I | Benedict I | 2.VI.575 | 30.VII.579 |  | Rome | IT |
| 63 | `rp:pelagius-ii` | Pelagius II | Pelagius II | 26.XI.579 | 7.II.590 |  | Rome | IT |
| 64 | `rp:gregorius-i` | Gregorius I | Gregory I | 3.IX.590 | 12.III.604 |  | Rome | IT |
| 65 | `rp:sabinianus-i` | Sabinianus I | Sabinian | ... III, 13.IX.604 | 22.II.606 |  | Blera, Tuscia | IT |
| 66 | `rp:bonifatius-iii` | Bonifatius III | Boniface III | 19.II.607 | 10.XI.607 |  | Rome | IT |
| 67 | `rp:bonifatius-iv` | Bonifatius IV | Boniface IV | 25.VIII.608 | 8.V.615 |  | Marsican territory | IT |
| 68 | `rp:adeodatus-i` | Adeodatus I | Deusdedit or Adeodatus I | 19.X.615 | 8.XI.618 |  | Rome | IT |
| 69 | `rp:bonifatius-v` | Bonifatius V | Boniface V | 23.XII.619 | 23.X.625 |  | Naples | IT |
| 70 | `rp:honorius-i` | Honorius I | Honorius I | 27.X.625 | 12.X.638 |  | Campania | IT |
| 71 | `rp:severinus-i` | Severinus I | Severinus | ... X.638, 28.V.640 | 2.VIII.640 |  | Rome | IT |
| 72 | `rp:ioannes-iv` | Ioannes IV | John IV | ... VIII, 24.XII.640 | 12.X.642 |  | Dalmatia | HR |
| 73 | `rp:theodorus-i` | Theodorus I | Theodore I | 12.X, 24.XI.642 | 14.V.649 |  | Jerusalem |  |
| 74 | `rp:martinus-i` | Martinus I | Martin I | 5.VII.649 | 16.IX.655 |  | Todi | IT |
| 75 | `rp:eugenius-i` | Eugenius I | Eugene I | 10.VIII.654 | 2.VI.657 |  | Rome | IT |
| 76 | `rp:vitalianus-i` | Vitalianus I | Vitalian | 30.VII.657 | 27.I.672 |  | Segni | IT |
| 77 | `rp:adeodatus-ii` | Adeodatus II | Adeodatus II | 11.IV.672 | 16.VI.676 |  | Rome | IT |
| 78 | `rp:donus-i` | Donus I | Donus | 2.XI.676 | 11.IV.678 |  | Rome | IT |
| 79 | `rp:agatho-i` | Agatho I | Agatho | 27.VI.678 | 10.I.681 |  | Sicily | IT |
| 80 | `rp:leo-ii` | Leo II | Leo II | ... I.681, 17.VIII.682 | 3.VII.683 |  | Sicily | IT |
| 81 | `rp:benedictus-ii` | Benedictus II | Benedict II | 26.VI.684 | 8.V.685 |  | Rome | IT |
| 82 | `rp:ioannes-v` | Ioannes V | John V | 23.VII.685 | 2.VIII.686 |  | Syria | SY |
| 83 | `rp:conon-i` | Conon I | Conon | 23.X.686 | 21.IX.687 |  | Unknown |  |
| 84 | `rp:sergius-i` | Sergius I | Sergius I | 15.XII.687 | 7.IX.701 |  | Syria | SY |
| 85 | `rp:ioannes-vi` | Ioannes VI | John VI | 30.X.701 | 11.I.705 |  | Greece | GR |
| 86 | `rp:ioannes-vii` | Ioannes VII | John VII | 1.III.705 | 18.X.707 |  | Greece | GR |
| 87 | `rp:sisinnius-i` | Sisinnius I | Sisinnius | 15.I.708 | 4.II.708 |  | Syria | SY |
| 88 | `rp:constantinus-i` | Constantinus I | Constantine | 25.III.708 | 9.IV.715 |  | Syria | SY |
| 89 | `rp:gregorius-ii` | Gregorius II | Gregory II | 19.V.715 | 11.II.731 |  | Rome | IT |
| 90 | `rp:gregorius-iii` | Gregorius III | Gregory III | 18.III.731 | 28.XI.741 |  | Syria | SY |
| 91 | `rp:zacharias-i` | Zacharias I | Zachary | 3.XII.741 | 15.III.752 |  | Greece | GR |
| 92 | `rp:stephanus-ii` | Stephanus II | Stephen II | 26.III.752 | 26.IV.757 |  | Rome | IT |
| 93 | `rp:paulus-i` | Paulus I | Paul I | ... IV, 29.V.757 | 28.VI.767 |  | Rome | IT |
| 94 | `rp:stephanus-iii` | Stephanus III | Stephen III | 1,7.VIII.768 | 24.I.772 |  | Sicily | IT |
| 95 | `rp:hadrianus-i` | Hadrianus I | Adrian I | 1,9.II.772 | 25.XII.795 |  | Rome | IT |
| 96 | `rp:leo-iii` | Leo III | Leo III | 26,27.XII.795 | 12.VI.816 |  | Rome | IT |
| 97 | `rp:stephanus-iv` | Stephanus IV | Stephen IV | 22.VI.816 | 24.I.817 |  | Rome | IT |
| 98 | `rp:paschalis-i` | Paschalis I | Paschal I | 25.I.817 | ... II-V.824 |  | Rome | IT |
| 99 | `rp:eugenius-ii` | Eugenius II | Eugene II | ... II-V.824 | ...VIII.827 |  | Rome | IT |
| 100 | `rp:valentinus-i` | Valentinus I | Valentine | ... VIII.827 | ...IX.827 |  | Rome | IT |
| 101 | `rp:gregorius-iv` | Gregorius IV | Gregory IV | ... IX.827, 29.III.828 | 25.I.844 |  | Rome | IT |
| 102 | `rp:sergius-ii` | Sergius II | Sergius II | 25.I.844 | 27.I.847 |  | Rome | IT |
| 103 | `rp:leo-iv` | Leo IV | Leo IV | ...I,10.V.847 | 17.VII.855 |  | Rome | IT |
| 104 | `rp:benedictus-iii` | Benedictus III | Benedict III | ...VII, 29.IX.855 | 17.IV.858 |  | Rome | IT |
| 105 | `rp:nicolaus-i` | Nicolaus I | Nicholas I | 24.IV.858 | 13.XI.867 |  | Rome | IT |
| 106 | `rp:hadrianus-ii` | Hadrianus II | Adrian II | 14.XII.867 | ...XI or XII.872 |  | Rome | IT |
| 107 | `rp:ioannes-viii` | Ioannes VIII | John VIII | 14.XII.872 | 16.XII.882 |  | Rome | IT |
| 108 | `rp:marinus-i` | Marinus I | Marinus I | ... XII.882 | 15.V.884 |  | Gallese | IT |
| 109 | `rp:hadrianus-iii` | Hadrianus III | Adrian III | 17.V.884 | ...VIII or IX.885 |  | Rome | IT |
| 110 | `rp:stephanus-v` | Stephanus V | Stephen V | ...IX.885 | 14.IX.891 |  | Rome | IT |
| 111 | `rp:formosus-i` | Formosus I | Formosus | 6.X.891 | 4.IV.896 |  | Rome? | IT |
| 112 | `rp:bonifatius-vi` | Bonifatius VI | Boniface VI | 11.IV.896 | 26.IV.896 |  | Rome | IT |
| 113 | `rp:stephanus-vi` | Stephanus VI | Stephen VI | ...V or VI.896 | ...VII or VIII.897 |  | Rome | IT |
| 114 | `rp:romanus-i` | Romanus I | Romanus | ...VII or VIII.897 | ...XI.897 |  | Gallese | IT |
| 115 | `rp:theodorus-ii` | Theodorus II | Theodore II | ...XII.897 | ...XII.897 or I.898 |  | Rome | IT |
| 116 | `rp:ioannes-ix` | Ioannes IX | John IX | ..XII.897 or I.898 | ...I-V.900 |  | Tivoli | IT |
| 117 | `rp:benedictus-iv` | Benedictus IV | Benedict IV | ...I-V.900 | ...VII.903 |  | Rome | IT |
| 118 | `rp:leo-v` | Leo V | Leo V | ... VII.903 | ... IX.903 |  | Ardea | IT |
| 119 | `rp:sergius-iii` | Sergius III | Sergius III | 29.I.904 | 14.IV.911 |  | Rome | IT |
| 120 | `rp:anastasius-iii` | Anastasius III | Anastasius III | ... VI or IX.911 | ... VI or VIII or X.913 |  | Rome | IT |
| 121 | `rp:lando-i` | Lando I | Lando | ... VII or XI.913 | ... III.914 |  | Sabina | IT |
| 122 | `rp:ioannes-x` | Ioannes X | John X | ... III or IV.914 | ... V or VI.928 |  | Tossignano (Imola) | IT |
| 123 | `rp:leo-vi` | Leo VI | Leo VI | ... V or VI.928 | ... XII.928 or I.929 |  | Rome | IT |
| 124 | `rp:stephanus-vii` | Stephanus VII | Stephen VII | ...I.929 | ...II.931 |  | Rome | IT |
| 125 | `rp:ioannes-xi` | Ioannes XI | John XI | ...III.931 | ...I.936 |  | Rome | IT |
| 126 | `rp:leo-vii` | Leo VII | Leo VII | ...I.936 | 13.VII.939 |  | Rome | IT |
| 127 | `rp:stephanus-viii` | Stephanus VIII | Stephen VIII | 14.VII.939 | ... X.942 |  | Rome | IT |
| 128 | `rp:marinus-ii` | Marinus II | Marinus II | 30.X,...XI.942 | ...V.946 |  | Rome | IT |
| 129 | `rp:agapitus-ii` | Agapitus II | Agapetus II | 10.V.946 | ...XII.955 |  | Rome | IT |
| 130 | `rp:ioannes-xii` | Ioannes XII | John XII | 16.XII.955 | 14.V.964 | Ottaviano | Counts of Tusculum | IT |
| 131 | `rp:leo-viii` | Leo VIII | Leo VIII | 4,6.XII.963 | ...III.965 |  | Rome | IT |
| 132 | `rp:benedictus-v` | Benedictus V | Benedict V | ...V.964 | 4.VII.964 or 965 |  | Rome | IT |
| 133 | `rp:ioannes-xiii` | Ioannes XIII | John XIII | 1.X.965 | 6.IX.972 |  | Rome | IT |
| 134 | `rp:benedictus-vi` | Benedictus VI | Benedict VI | ...XII.972, 19.I.973 | ...VII.974 |  | Rome | IT |
| 135 | `rp:benedictus-vii` | Benedictus VII | Benedict VII | ...X.974 | 10.VII.983 |  | Rome | IT |
| 136 | `rp:ioannes-xiv` | Ioannes XIV | John XIV | ...XI or XII.983 | 20.VIII.984 | Pietro | Pavia | IT |
| 137 | `rp:ioannes-xv` | Ioannes XV | John XV | ...VIII.985 | ...III.996 |  | Rome | IT |
| 138 | `rp:gregorius-v` | Gregorius V | Gregory V | 3.V.996 | ...II or III.999 | Bruno of Carinthia | Saxony | DE |
| 139 | `rp:silvester-ii` | Silvester II | Sylvester II | 2.IV.999 | 12.V.1003 | Gerbert | Aquitaine | FR |
| 140 | `rp:ioannes-xvii` | Ioannes XVII | John XVII | 16.V.1003 | 6.XI.1003 | Siccone | Rome | IT |
| 141 | `rp:ioannes-xviii` | Ioannes XVIII | John XVIII | 25.XII.1003 | ...VI or VII.1009 | Fasano | Rome | IT |
| 142 | `rp:sergius-iv` | Sergius IV | Sergius IV | 31.VII.1009 | 12.V.1012 | Pietro | Rome | IT |
| 143 | `rp:benedictus-viii` | Benedictus VIII | Benedict VIII | 18.V.1012 | 9.IV.1024 | Teofilatto dei conti di Tuscolo | Rome? | IT |
| 144 | `rp:ioannes-xix` | Ioannes XIX | John XIX | 19.IV.1024 | ...1032 | Romano dei conti di Tuscolo | Rome? | IT |
| 145 | `rp:benedictus-ix` | Benedictus IX | Benedict IX | ...VIII or IX.1032 | ...IX.1044 | Theophylactus of Tusculum | Rome? | IT |
| 146 | `rp:silvester-iii` | Silvester III | Sylvester III | 13 or 20.I.1045 | ...III.1045 | Giovanni | Rome | IT |
| 147 | `rp:benedictus-ix` | Benedictus IX | Benedict IX | 10.III.1045 | 1.V.1045 | Theophylactus of Tusculum | Rome? | IT |
| 148 | `rp:gregorius-vi` | Gregorius VI | Gregory VI | 1.V.1045 | 20.XII.1046 | Giovanni Graziano | Rome | IT |
| 149 | `rp:clemens-ii` | Clemens II | Clement II | 24.XII.1046 | 9.X.1047 | Suidger, Graf von Morsleben und Hornburg | Saxony | DE |
| 150 | `rp:benedictus-ix` | Benedictus IX | Benedict IX | ...X.1047 | ... VIII.1048 | Theophylactus of Tusculum | Rome? | IT |
| 151 | `rp:damasus-ii` | Damasus II | Damasus II | 17.VII.1048 | 9.VIII.1048 | Poppo | Tyrol | DE |
| 152 | `rp:leo-ix` | Leo IX | Leo IX | 2,12.II.1049 | 19.IV.1054 | Bruno of Eguisheim-Dagsburg | Alsace | FR |
| 153 | `rp:victor-ii` | Victor II | Victor II | 13.IV.1055 | 28.VII.1057 | Gebhard Of Dollnstein-hirschberg | Swabia | DE |
| 154 | `rp:stephanus-ix` | Stephanus IX | Stephen IX | 2,3.VIII.1057 | 29.III.1058 | Frédéric de Lorraine | Lorraine? | FR |
| 155 | `rp:nicolaus-ii` | Nicolaus II | Nicholas II | ...XII.1058, 24.I.1059 | 27.VII.1061 | Gérard | Bourgogne | FR |
| 156 | `rp:alexander-ii` | Alexander II | Alexander II | 30.IX, 1.X.1061 | 21.IV.1073 | Anselmo | Baggio (Milano) | IT |
| 157 | `rp:gregorius-vii` | Gregorius VII | Gregory VII | 22.IV,30.VI.1073 | 25.V.1085 | Ildebrando | Tuscia | IT |
| 158 | `rp:victor-iii` | Victor III | Victor III | 24.V.1086, 9.V.1087 | 16.IX.1087 | Dauferio (Desiderio) | Benevento | IT |
| 159 | `rp:urbanus-ii` | Urbanus II | Urban II | 12.III.1088 | 29.VII.1099 | Odo of Lagery | Châtillon-sur-Marne | FR |
| 160 | `rp:paschalis-ii` | Paschalis II | Paschal II | 13,14.VIII.1099 | 21.I.1118 | Raniero | Bleda or Galeata | IT |
| 161 | `rp:gelasius-ii` | Gelasius II | Gelasius II | 24.I,10.III.1118 | 28.I.1119 | Giovanni Caetani | Gaeta | IT |
| 162 | `rp:callistus-ii` | Callistus II | Callixtus II | 2,9.II.1119 | 13 or 14.XII.1124 | Guy of Burgundy | Quingey | FR |
| 163 | `rp:honorius-ii` | Honorius II | Honorius II | 15,21.XII.1124 | 13 or 14.II.1130 | Lamberto Scannabecchi | Fiagnano (Imola) | IT |
| 164 | `rp:innocentius-ii` | Innocentius II | Innocent II | 14,23.II.1130 | 24.IX.1143 | Gregorio Papareschi | Rome | IT |
| 165 | `rp:caelestinus-ii` | Caelestinus II | Celestine II | 26.IX,3.X.1143 | 8.III.1144 | Guido | Città di Castello | IT |
| 166 | `rp:lucius-ii` | Lucius II | Lucius II | 12.III.1144 | 15.II.1145 | Gerardo | Bologna | IT |
| 167 | `rp:eugenius-iii` | Eugenius III | Eugene III | 15,18.II.1145 | 8.VII.1153 | Bernardo | Pisa | IT |
| 168 | `rp:anastasius-iv` | Anastasius IV | Anastasius IV | 12.VII.1153 | 3.XII.1154 | Corrado | Rome | IT |
| 169 | `rp:hadrianus-iv` | Hadrianus IV | Adrian IV | 4,5.XII.1154 | 1.IX.1159 | Nicholas Breakspear | Abbot's Lagnley (Hertfordshire) | GB |
| 170 | `rp:alexander-iii` | Alexander III | Alexander III | 7,20.IX.1159 | 30.VIII.1181 | Rolando Bandinelli | Siena | IT |
| 171 | `rp:lucius-iii` | Lucius III | Lucius III | 1. 6.IX.1181 | 25.IX.1185 | Ubaldo Allucingoli | Lucca | IT |
| 172 | `rp:urbanus-iii` | Urbanus III | Urban III | 25.XI,1.XII.1185 | 20.X.1187 | Umberto Crivelli | Milan | IT |
| 173 | `rp:gregorius-viii` | Gregorius VIII | Gregory VIII | 21.25.X.1187 | 17.XII.1187 | Alberto di Morra | Benevento | IT |
| 174 | `rp:clemens-iii` | Clemens III | Clement III | 19,20.XII.1187 | ...III.1191 | Paolo Scolari | Rome | IT |
| 175 | `rp:caelestinus-iii` | Caelestinus III | Celestine III | 10,14.IV.1191 | 8.I.1198 | Giacinto Bobone | Rome | IT |
| 176 | `rp:innocentius-iii` | Innocentius III | Innocent III | 8.I,22.II.1198 | 16.VII.1216 | Lotario dei conti di Segni | Gavignano (Rome) | IT |
| 177 | `rp:honorius-iii` | Honorius III | Honorius III | 18,24.VII.1216 | 18.III.1227 | Cencio | Rome | IT |
| 178 | `rp:gregorius-ix` | Gregorius IX | Gregory IX | 19,21.III.1227 | 22.VIII.1241 | Ugolino di Segni | Anagni | IT |
| 179 | `rp:caelestinus-iv` | Caelestinus IV | Celestine IV | 25,28.X.1241 | 10.XI.1241 | Goffredo da Castiglione | Milan | IT |
| 180 | `rp:innocentius-iv` | Innocentius IV | Innocent IV | 25,28.VI.1243 | 7.XII.1254 | Sinibaldo Fieschi | Lavagna (Genoa) | IT |
| 181 | `rp:alexander-iv` | Alexander IV | Alexander IV | 12,20.XII.1254 | 25.V.1261 | Rinaldo di Jenne | Jenne (Rome) | IT |
| 182 | `rp:urbanus-iv` | Urbanus IV | Urban IV | 29.VIII,4.IX.1261 | 2.X.1264 | Jacques Pantaléon | Troyes | FR |
| 183 | `rp:clemens-iv` | Clemens IV | Clement IV | 5,22.II.1265 | 29.XI.1268 | Gui Foulques | Saint-Gilles (Southern French) | FR |
| 184 | `rp:gregorius-x` | Gregorius X | Gregory X | 1.IX.1271,27.III.1272 | 10.I.1276 | Tebaldo Visconti | Piacenza | IT |
| 185 | `rp:innocentius-v` | Innocentius V | Innocent V | 21.I,22.II.1276 | 22.VI.1276 | Pierre De Tarentaise | Savoy | FR |
| 186 | `rp:hadrianus-v` | Hadrianus V | Adrian V | 11.VII.1276 | 18.VIII.1276 | Ottobono Fieschi | Genoa | IT |
| 187 | `rp:ioannes-xxi` | Ioannes XXI | John XXI | 16,20.IX.1276 | 20.V.1277 | Pedro Julião or Pedro Hispano | Lisbon | PT |
| 188 | `rp:nicolaus-iii` | Nicolaus III | Nicholas III | 25.XI, 26.XII.1277 | 22.VIII.1280 | Giovanni Gaetano Orsini | Rome | IT |
| 189 | `rp:martinus-iv` | Martinus IV | Martin IV | 22.II,23.III.1281 | 29.III.1285 | Simon de Brie or of Brion or of Mainpincien | France | FR |
| 190 | `rp:honorius-iv` | Honorius IV | Honorius IV | 2.IV, 20.V.1285 | 3.IV.1287 | Giacomo Savelli | Rome | IT |
| 191 | `rp:nicolaus-iv` | Nicolaus IV | Nicholas IV | 22.II.1288 | 4.IV.1292 | Girolamo | Lisciano (Ascoli PIceno) | IT |
| 192 | `rp:caelestinus-v` | Caelestinus V | Celestine V | 5.VII, 29.VIII.1294 | 13.XII.1294 | Pietro del Morrone | Molise | IT |
| 193 | `rp:bonifatius-viii` | Bonifatius VIII | Boniface VIII | 24.XII.1294, 23.I.1295 | 11.X.1303 | Benedetto Caetani | Anagni | IT |
| 194 | `rp:benedictus-xi` | Benedictus XI | Benedict XI | 22,27.X.1303 | 7.VII.1304 | Niccolò di Boccasio | Treviso | IT |
| 195 | `rp:clemens-v` | Clemens V | Clement V | 5.VI, 14.XI.1305 | 20.IV.1314 | Bertrand de Got | Villandraut (Gironde) | FR |
| 196 | `rp:ioannes-xxii` | Ioannes XXII | John XXII | 7.VIII,5.IX.1316 | 4.XII.1334 | Jacques Duèse | Cahors | FR |
| 197 | `rp:benedictus-xii` | Benedictus XII | Benedict XII | 20.XII.1334, 8.I.1335 | 25.IV.1342 | Jacques Fournier | Saverdun (Southern France) | FR |
| 198 | `rp:clemens-vi` | Clemens VI | Clement VI | 7,19.V.1342 | 6.XII.1352 | Pierre Roger | Maumont (Limousin) | FR |
| 199 | `rp:innocentius-vi` | Innocentius VI | Innocent VI | 18,30.XII.1352 | 12.IX.1362 | Étienne Aubert | Monts (Limousin) | FR |
| 200 | `rp:urbanus-v` | Urbanus V | Urban V | 28.IX,6.XI.1362 | 19.XII.1370 | Guillaume Grimoard | Grizac (Southern France) | FR |
| 201 | `rp:gregorius-xi` | Gregorius XI | Gregory XI | 30.XII.1370, 3.I.1371 | 26.III.1378 | Pierre Roger de Beaufort | Rosiers d'Egletons (Limousin) | FR |
| 202 | `rp:urbanus-vi` | Urbanus VI | Urban VI | 8,18.IV.1378 | 15.X.1389 | Bartolomeo Prignano | Naples | IT |
| 203 | `rp:bonifatius-ix` | Bonifatius IX | Boniface IX | 2,9.XI.1389 | 1.X.1404 | Pietro Tomacelli | Naples | IT |
| 204 | `rp:innocentius-vii` | Innocentius VII | Innocent VII | 17.X,11.XI.1404 | 6.XI.1406 | Cosma Migliorati | Sulmona | IT |
| 205 | `rp:gregorius-xii` | Gregorius XII | Gregory XII | 30.XI,19.XII.1406 | 4.VII.1415 | Angelo Correr | Venice | IT |
| 206 | `rp:martinus-v` | Martinus V | Martin V | 11,21.XI.1417 | 20.II.1431 | Oddone Colonna | Genazzano | IT |
| 207 | `rp:eugenius-iv` | Eugenius IV | Eugene IV | 3,11.III.1431 | 23.II.1447 | Gabriele Condulmer | Venice | IT |
| 208 | `rp:nicolaus-v` | Nicolaus V | Nicholas V | 6,19.III.1447 | 24.III.1455 | Tommaso Parentucelli | Sarzana | IT |
| 209 | `rp:callistus-iii` | Callistus III | Callixtus III | 8,20.IV.1455 | 6.VIII.1458 | Alonso Borja | Torre de Canals, Játiva (Valencia) | ES |
| 210 | `rp:pius-ii` | Pius II | Pius II | 19.VIII, 3.IX.1458 | 14.VIII.1464 | Enea Silvio Piccolomini | Corsignano (Siena) | IT |
| 211 | `rp:paulus-ii` | Paulus II | Paul II | 30.VIII, 16.IX.1464 | 26.VII.1471 | Pietro Barbo | Venice | IT |
| 212 | `rp:xystus-iv` | Xystus IV | Sixtus IV | 1,9,25.VIII.1471 | 12.VIII.1484 | Francesco della Rovere | Celle (Savona) | IT |
| 213 | `rp:innocentius-viii` | Innocentius VIII | Innocent VIII | 29.VIII, 12.IX.1484 | 25.VII.1492 | Giovanni Battista Cibo | Genoa | IT |
| 214 | `rp:alexander-vi` | Alexander VI | Alexander VI | 11,26.VIII.1492 | 18.VIII.1503 | Rodrigo de Borja | Játiva (Valencia) | ES |
| 215 | `rp:pius-iii` | Pius III | Pius III | 22.IX, 1,8.X.1503 | 18.X.1503 | Francesco Todeschini-Piccolomini | Siena | IT |
| 216 | `rp:iulius-ii` | Iulius II | Julius II | 1,26.XI.1503 | 21.II.1513 | Giuliano della Rovere | Albisola (Savona) | IT |
| 217 | `rp:leo-x` | Leo X | Leo X | 11,19.III.1513 | 1.XII.1521 | Giovanni de' Medici | Florence | IT |
| 218 | `rp:hadrianus-vi` | Hadrianus VI | Adrian VI | 9.I,31.VIII.1522 | 14.IX.1523 | Adriaan Florensz | Utrecht | NL |
| 219 | `rp:clemens-vii` | Clemens VII | Clement VII | 19,26.XI.1523 | 25.IX.1534 | Giulio de' Medici | Florence | IT |
| 220 | `rp:paulus-iii` | Paulus III | Paul III | 13.X, 3.XI.1534 | 10.XI.1549 | Alessandro Farnese | Canino (Viterbo) | IT |
| 221 | `rp:iulius-iii` | Iulius III | Julius III | 7,22.II.1550 | 23.III.1555 | Giovanni Maria Ciocchi del Monte | Rome | IT |
| 222 | `rp:marcellus-ii` | Marcellus II | Marcellus II | 9,10.IV.1555 | 1.V.1555 | Marcello Cervini | Montefano | IT |
| 223 | `rp:paulus-iv` | Paulus IV | Paul IV | 23,26.V.1555 | 18.VIII.1559 | Gian Pietro Carafa | Capriglia (Avellino) | IT |
| 224 | `rp:pius-iv` | Pius IV | Pius IV | 26.XII.1559, 6.I.1560 | 9.XII.1565 | Giovan Angelo Medici | Milan | IT |
| 225 | `rp:pius-v` | Pius V | Pius V | 7,17.I.1566 | 1.V.1572 | Antonio (Michele) Ghisleri | Bosco (Alessandria) | IT |
| 226 | `rp:gregorius-xiii` | Gregorius XIII | Gregory XIII | 13,25.V.1572 | 10.IV.1585 | Ugo Boncompagni | Bologna | IT |
| 227 | `rp:xystus-v` | Xystus V | Sixtus V | 24.IV, 1.V.1585 | 27.VIII.1590 | Felice Peretti | Grottammare (Ascoli Piceno) | IT |
| 228 | `rp:urbanus-vii` | Urbanus VII | Urban VII | 15.IX.1590 | 27.IX.1590 | Giambattista Castagna | Rome | IT |
| 229 | `rp:gregorius-xiv` | Gregorius XIV | Gregory XIV | 5,8.XII.1590 | 16.X.1591 | Niccolò Sfondrati | Somma Lombarda | IT |
| 230 | `rp:innocentius-ix` | Innocentius IX | Innocent IX | 29.X,3.XI.1591 | 30.XII.1591 | Giovan Antonio Facchinetti | Bologna | IT |
| 231 | `rp:clemens-viii` | Clemens VIII | Clement VIII | 30.I,9.II.1592 | 3.III.1605 | Ippolito Aldobrandini | Fano | IT |
| 232 | `rp:leo-xi` | Leo XI | Leo XI | 1,10.IV.1605 | 27.IV.1605 | Alessandro de' Medici | Florence | IT |
| 233 | `rp:paulus-v` | Paulus V | Paul V | 16,29.V.1605 | 28.I.1621 | Camillo Borghese | Rome | IT |
| 234 | `rp:gregorius-xv` | Gregorius XV | Gregory XV | 9,14.II.1621 | 8.VII.1623 | Alessandro Ludovisi | Bologna | IT |
| 235 | `rp:urbanus-viii` | Urbanus VIII | Urban VIII | 6.VIII, 29.IX.1623 | 29.VII.1644 | Maffeo Barberini | Florence | IT |
| 236 | `rp:innocentius-x` | Innocentius X | Innocent X | 15.IX,4.X.1644 | 7.I.1655 | Giovanni Battista Pamphilj | Rome | IT |
| 237 | `rp:alexander-vii` | Alexander VII | Alexander VII | 7,18.IV.1655 | 22.V.1667 | Fabio Chigi | Siena | IT |
| 238 | `rp:clemens-ix` | Clemens IX | Clement IX | 20,26.VI.1667 | 9.XII.1669 | Giulio Rospigliosi | Pistoia | IT |
| 239 | `rp:clemens-x` | Clemens X | Clement X | 29.IV,11.V.1670 | 22.VII.1676 | Emilio Altieri | Rome | IT |
| 240 | `rp:innocentius-xi` | Innocentius XI | Innocent XI | 21.IX, 4.X.1676 | 12.VIII.1689 | Benedetto Odescalchi | Como | IT |
| 241 | `rp:alexander-viii` | Alexander VIII | Alexander VIII | 6,16.X.1689 | 1.II.1691 | Pietro Ottoboni | Venice | IT |
| 242 | `rp:innocentius-xii` | Innocentius XII | Innocent XII | 12,15.VII.1691 | 27.IX.1700 | Antonio Pignatelli | Spinazzola | IT |
| 243 | `rp:clemens-xi` | Clemens XI | Clement XI | 23,30.XI, 8.XII.1700 | 19.III.1721 | Giovanni Francesco Albani | Urbino | IT |
| 244 | `rp:innocentius-xiii` | Innocentius XIII | Innocent XIII | 8,18.V.1721 | 7.III.1724 | Michelangelo Conti | Poli | IT |
| 245 | `rp:benedictus-xiii` | Benedictus XIII | Benedict XIII | 29.V, 4.VI.1724 | 21.II.1730 | Pietro Francesco (Vincenzo Maria) Orsini | Gravina | IT |
| 246 | `rp:clemens-xii` | Clemens XII | Clement XII | 12,16.VII.1730 | 6.II.1740 | Lorenzo Corsini | Florence | IT |
| 247 | `rp:benedictus-xiv` | Benedictus XIV | Benedict XIV | 17,22.VIII.1740 | 3.V.1758 | Prospero Lambertini | Bologna | IT |
| 248 | `rp:clemens-xiii` | Clemens XIII | Clement XIII | 6,16.VII.1758 | 2.II.1769 | Carlo Rezzonico | Venice | IT |
| 249 | `rp:clemens-xiv` | Clemens XIV | Clement XIV | 19,28.V, 4.VI.1769 | 22.IX.1774 | Giovanni Vincenzo Antonio (Lorenzo) Ganganelli | Sant'Arcangelo di Romagna | IT |
| 250 | `rp:pius-vi` | Pius VI | Pius VI | 15,22.II.1775 | 29.VIII.1799 | Giannangelo Braschi | Cesena | IT |
| 251 | `rp:pius-vii` | Pius VII | Pius VII | 14,21.III.1800 | 20.VIII.1823 | Barnaba (Gregorio) Chiaramonti | Cesena | IT |
| 252 | `rp:leo-xii` | Leo XII | Leo XII | 28.IX, 5.X.1823 | 10.II.1829 | Annibale della Genga | Monticelli di Genga (Fabriano) | IT |
| 253 | `rp:pius-viii` | Pius VIII | Pius VIII | 31.III, 5.IV.1829 | 30.XI.1830 | Francesco Saverio Castiglioni | Cingoli | IT |
| 254 | `rp:gregorius-xvi` | Gregorius XVI | Gregory XVI | 2,6.II.1831 | 1.VI.1846 | Bartolomeo Alberto (Mauro) Cappellari | Belluno | IT |
| 255 | `rp:pius-ix` | Pius IX | Pius IX | 16,21.VI.1846 | 7.II.1878 | Giovanni Maria Mastai Ferretti | Senigallia | IT |
| 256 | `rp:leo-xiii` | Leo XIII | Leo XIII | 20.II, 3.III.1878 | 20.VII.1903 | Vincenzo Gioacchino Pecci | Carpineto Romano | IT |
| 257 | `rp:pius-x` | Pius X | Pius X | 4,9.VIII.1903 | 20.VIII.1914 | Giuseppe Melchiorre Sarto | Riese (Treviso) | IT |
| 258 | `rp:benedictus-xv` | Benedictus XV | Benedict XV | 3,6.IX.1914 | 22.I.1922 | Giacomo della Chiesa | Genoa | IT |
| 259 | `rp:pius-xi` | Pius XI | Pius XI | 6,12.II.1922 | 10.II.1939 | Achille Ratti | Desio (Milan) | IT |
| 260 | `rp:pius-xii` | Pius XII | Pius XII | 2,12.III.1939 | 9.X.1958 | Eugenio Pacelli | Rome | IT |
| 261 | `rp:ioannes-xxiii` | Ioannes XXIII | John XXIII | 28.X, 4.XI.1958 | 3.VI.1963 | Angelo Giuseppe Roncalli | Sotto il Monte (Bergamo) | IT |
| 262 | `rp:paulus-vi` | Paulus VI | Paul VI | 21,30.VI.1963 | 6.VIII.1978 | Giovanni Battista Montini | Concesio (Brescia) | IT |
| 263 | `rp:ioannes-paulus-i` | Ioannes Paulus I | John Paul I | 26.VIII, 3.IX.1978 | 28.IX.1978 | Albino Luciani | Forno di Canale (Belluno) | IT |
| 264 | `rp:ioannes-paulus-ii` | Ioannes Paulus II | John Paul II | 16,22.X.1978 | 2.IV.2005 | Karol Wojtyła | Wadowice (Kraków) | PL |
| 265 | `rp:benedictus-xvi` | Benedictus XVI | Benedict XVI | 19,24.IV.2005 | 28.II.2013 | Joseph Ratzinger | Marktl am Inn (Bavaria) | DE |
| 266 | `rp:franciscus-i` | Franciscus I | Francis | 13,19.III.2013 | 21.IV.2025 | Jorge Mario Bergoglio | Buenos Aires (Argentina) | AR |
| 267 | `rp:leo-xiv` | Leo XIV | Leo XIV | 8,18.V.2025 |  | Robert Francis Prevost | Chicago | US |

**Orthography.** Identifiers are minted from the Latin form of the regnal name (the `Latin name` column), for consistency with CRMEDR and the sibling registries; the `Papal name` column remains the table's verbatim English text. Where the Martyrologium Romanum (2004) names a pope, its spelling is used, and each name keeps one spelling across all its ordinals: the table prints "Callistus I" but "Callixtus II" and "Callixtus III", and the registry mints `rp:callistus-i`, `rp:callistus-ii` and `rp:callistus-iii`; the Martyrologium writes "Xystus" for Sixtus I–III, so Sixtus IV and V are `rp:xystus-iv` and `rp:xystus-v`. The other spellings are kept as Latin aliases in `data/pontiffs.json`.
