#pragma once

#include <cstdint>
#include <string>

inline bool parse_voice_color(const std::string &input, uint32_t &color) {
  if (input.size() == 7 && input[0] == '#') {
    uint32_t value = 0;
    for (size_t i = 1; i < input.size(); ++i) {
      char c = input[i];
      value <<= 4;
      if (c >= '0' && c <= '9') value |= c - '0';
      else if (c >= 'a' && c <= 'f') value |= c - 'a' + 10;
      else if (c >= 'A' && c <= 'F') value |= c - 'A' + 10;
      else return false;
    }
    color = value;
    return true;
  }

  std::string name = input;
  for (char &c : name)
    if (c >= 'A' && c <= 'Z') c += 'a' - 'A';

  static const struct {
    const char *name;
    uint32_t value;
  } colors[] = {
      {"black", 0x000000}, {"white", 0xFFFFFF}, {"red", 0xFF0000},
      {"green", 0x008000}, {"blue", 0x0000FF}, {"yellow", 0xFFFF00},
      {"orange", 0xFFA500}, {"purple", 0x800080}, {"pink", 0xFFC0CB},
      {"cyan", 0x00FFFF}, {"aqua", 0x00FFFF}, {"magenta", 0xFF00FF},
      {"fuchsia", 0xFF00FF}, {"lime", 0x00FF00}, {"gray", 0x808080},
      {"grey", 0x808080}, {"silver", 0xC0C0C0}, {"maroon", 0x800000},
      {"olive", 0x808000}, {"navy", 0x000080}, {"teal", 0x008080},
      {"brown", 0xA52A2A}, {"gold", 0xFFD700}, {"violet", 0xEE82EE},
  };
  for (const auto &entry : colors) {
    if (name == entry.name) {
      color = entry.value;
      return true;
    }
  }
  return false;
}
