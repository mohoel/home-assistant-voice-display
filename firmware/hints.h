#pragma once

// Anstehende Hinweise der Display-Variante (show_hint, notify, notify_clear in
// packages/display/core.yaml, Anzeige in packages/display/ui.yaml).
//
// Jeder Hinweis traegt ein Kennzeichen (tag). Ein neuer mit demselben tag
// ersetzt den alten, verschiedene stehen nebeneinander an und gezeigt wird der
// juengste. Laeuft er ab oder wird er abgeraeumt, kommt der darunter wieder
// zum Vorschein, solange seine Zeit noch laeuft. show_hint nutzt den leeren
// tag und verhaelt sich damit wie immer.

#include <algorithm>
#include <cstdint>
#include <string>
#include <vector>

namespace hints {

struct Hint {
  std::string tag, icon, text;
  uint32_t start, duration;
};

// Obergrenze, damit eine fehlerhafte Automation nicht den Speicher fuellt.
static const size_t MAX_HINTS = 6;

inline std::vector<Hint> &all() {
  static std::vector<Hint> list;
  return list;
}

inline bool drop(const std::string &tag) {
  auto &list = all();
  const size_t before = list.size();
  list.erase(std::remove_if(list.begin(), list.end(), [&](const Hint &h) { return h.tag == tag; }), list.end());
  return list.size() != before;
}

inline void put(const std::string &tag, const std::string &icon, const std::string &text, int seconds, uint32_t now) {
  drop(tag);
  auto &list = all();
  if (list.size() >= MAX_HINTS)
    list.erase(list.begin());
  // Ohne sinnvolle Angabe zehn Sekunden, hoechstens eine Stunde.
  const uint32_t s = seconds <= 0 ? 10 : (seconds > 3600 ? 3600 : seconds);
  list.push_back({tag, icon, text, now, s * 1000});
}

// Wirft Abgelaufenes weg und liefert den juengsten Hinweis, sonst nullptr.
inline const Hint *top(uint32_t now) {
  auto &list = all();
  list.erase(std::remove_if(list.begin(), list.end(), [&](const Hint &h) { return now - h.start >= h.duration; }),
             list.end());
  return list.empty() ? nullptr : &list.back();
}

inline uint32_t remaining(uint32_t now) {
  const Hint *h = top(now);
  return h == nullptr ? 1 : h->duration - (now - h->start);
}

// Kuerzt den Text einer notify-Benachrichtigung fuer das runde Display. Mira
// haengt an "1 Nachricht wartet" noch " – frag: ..." an und trennt
// Anrufbeantworter und verpasste Anrufe mit " · ": Ersteres faellt bei langen
// Texten weg, Letzteres wird zum Zeilenumbruch. Kurze Texte wie "Haustür – offen"
// behalten ihren Gedankenstrich.
inline std::string shorten(std::string text) {
  static const size_t LONG_TEXT = 40;  // Bytes, Umlaute zaehlen doppelt
  static const std::string DASH = " \u2013 ", DOT = " \u00B7 ";
  if (text.size() > LONG_TEXT) {
    const size_t cut = text.find(DASH);
    if (cut != std::string::npos && cut > 0)
      text.resize(cut);
  }
  for (size_t at; (at = text.find(DOT)) != std::string::npos;)
    text.replace(at, DOT.size(), "\n");
  return text;
}

}  // namespace hints
