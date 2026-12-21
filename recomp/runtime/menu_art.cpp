// Menu art: the fighters' illustrations from the game's versus screen, built at start-up from the player's own
// sprite ROMs. Only the recipe is stored here (tile numbers, sizes, where the colours are), never any artwork.
//
// How they were found (2026-12-15, NOTES.md "Menu art"): each of the 14 fighters was picked in turn in a
// headless run, and on the versus screen SAMS64_2_SPRITES showed player 1's picture as sprite blocks of
// sequential 16x16 tiles, 256 colours, palette bank 9 (one block, or two or four where the picture is taller
// or wider than 16 tiles). SAMS64_2_PALBANKS=9 gave the colours, found in the program ROM 0x2000 apart from
// 0x6AA000 (13 of the 14; 7 is at 0x6BE400). Most pictures are also in the game's sprite-picture table at program
// ROM 0x803F1A (12-byte records { 02 05 cols-1 rows-1, 00 bank, x, y, tile }), but not all, so the numbers are
// written out here. The names are by select-screen position (the cursor's order from the start, going
// right); the ROM's own name lists are left over from the first game.
// At start-up each picture is checked against the player's ROMs: its colours must be a real palette and its
// tiles must not be blank.
#include "menu_art.h"
#include "hw.h"
#include "video.h"

#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <string>

namespace {

struct Recipe { uint32_t tile; uint8_t cols, rows; uint32_t palette; };
const Recipe kRecipes[] = {
    {0x0B0B2, 15, 22, 0x6C4000},   //  0 Asura (where the cursor starts)
    {0x0A424, 15, 21, 0x6C6000},   //  1
    {0x183AA, 14, 14, 0x6B0000},   //  2
    {0x0614C, 12, 20, 0x6B6000},   //  3
    {0x09612, 15, 19, 0x6B4000},   //  4
    {0x08702, 14, 19, 0x6BE000},   //  5
    {0x1C304, 14, 15, 0x6AA000},   //  6
    {0x0564C, 12, 19, 0x6BE400},   //  7 the girl with the pink orb. The game draws her blended and a little smaller,
                                   //    and dimmed on the versus screen, so her colours were found by brightness
                                   //    (2026-12-19): full strength in the ROM at 0x6BE400.
    {0x0A69A, 16, 20, 0x6AE000},   //  8
    {0x066FA, 13, 19, 0x6AC000},   //  9
    {0x08F82, 14, 20, 0x6B2000},   // 10
    {0x080EA, 13, 20, 0x6B8000},   // 11
    {0x0C13A, 19, 21, 0x6BA000},   // 12
    {0x059E2, 13, 18, 0x6BC000},   // 13
};
constexpr int kPictures = (int)(sizeof kRecipes / sizeof kRecipes[0]);

std::vector<MenuArt> g_art;

// Trim fully transparent borders so the picture fills its frame.
void trim(MenuArt& a) {
    int x0 = a.w, y0 = a.h, x1 = -1, y1 = -1;
    for (int y = 0; y < a.h; y++)
        for (int x = 0; x < a.w; x++)
            if (a.pixels[(size_t)y * a.w + x] >> 24) { x0 = std::min(x0, x); x1 = std::max(x1, x); y0 = std::min(y0, y); y1 = std::max(y1, y); }
    if (x1 < 0) return;
    std::vector<uint32_t> t((size_t)(x1 - x0 + 1) * (y1 - y0 + 1));
    for (int y = y0; y <= y1; y++)
        for (int x = x0; x <= x1; x++) t[(size_t)(y - y0) * (x1 - x0 + 1) + (x - x0)] = a.pixels[(size_t)y * a.w + x];
    a.pixels.swap(t);
    a.w = x1 - x0 + 1; a.h = y1 - y0 + 1;
}

void save_bmp(const MenuArt& a, const std::string& path) {
    FILE* f = fopen(path.c_str(), "wb");
    if (!f) return;
    const uint32_t img = (uint32_t)(a.w * a.h * 4);
    uint8_t h[54] = {'B', 'M'};
    auto put32 = [&](int at, uint32_t v) { for (int i = 0; i < 4; i++) h[at + i] = (uint8_t)(v >> (8 * i)); };
    put32(2, 54 + img); put32(10, 54); put32(14, 40); put32(18, (uint32_t)a.w); put32(22, (uint32_t)-a.h);
    h[26] = 1; h[28] = 32; put32(34, img);
    fwrite(h, 1, 54, f);
    fwrite(a.pixels.data(), 1, img, f);
    fclose(f);
}

// The pause menu's look for a picture (design A, as ReFury's): the menu draws it in the strip's own colours by
// its brightness (fe_ui_d3d11.cpp, mode 4), so here a little of the colour is taken out and the whole dimmed a touch.
void tone_for_menu(MenuArt& a) {
    constexpr float keep_colour = 0.85f, brightness = 0.92f;
    for (uint32_t& p : a.pixels) {
        if (!(p >> 24)) continue;
        const float r = (float)((p >> 16) & 0xFF), g = (float)((p >> 8) & 0xFF), b = (float)(p & 0xFF);
        const float grey = 0.299f * r + 0.587f * g + 0.114f * b;
        auto ch = [&](float c) { return (uint32_t)std::clamp((grey + (c - grey) * keep_colour) * brightness + 0.5f, 0.0f, 255.0f); };
        p = (p & 0xFF000000u) | ch(r) << 16 | ch(g) << 8 | ch(b);
    }
}

// One picture from its recipe. False if the player's ROMs don't hold what this was written for.
bool build(int picture, MenuArt& a) {
    const Recipe& r = kRecipes[picture];
    uint32_t pal[256];
    int distinct = 0;
    for (int i = 0; i < 256; i++) {
        pal[i] = hw_cart_read32(r.palette + i * 4);
        if (i && (pal[i] & 0xFFFFFF) != (pal[1] & 0xFFFFFF)) distinct++;
    }
    if (distinct < 32) return false;                 // a placeholder (one colour), not a picture's palette

    // A sprite block is at most 16 x 16 tiles, so the game draws a picture as blocks, each a run of
    // sequential tiles: 16 rows at a time, and within those rows 16 columns at a time.
    SpritePiece pieces[8];
    int n = 0;
    uint32_t next = r.tile;
    for (int y = 0; y < r.rows; y += 16)
        for (int x = 0; x < r.cols; x += 16) {
            const int w = std::min(16, r.cols - x), h = std::min(16, r.rows - y);
            pieces[n++] = {next, x * 16, y * 16, w, h};
            next += (uint32_t)(w * h * 2);
        }
    char name[64];
    snprintf(name, sizeof name, "picture %d", picture);
    a.name = name;
    if (!video_build_sprite_picture(pieces, n, pal, a.pixels, a.w, a.h)) return false;
    trim(a);
    return a.w > 32 && a.h > 32;                     // blank tiles trim away to nothing
}

} // namespace

void menu_art_build(void) {
    g_art.clear();
    const char* dump = getenv("SAMS64_2_DUMP_ART");        // diagnostics: save them all as .bmp, in full colour
    for (int i = 0; i < kPictures; i++) {
        MenuArt a;
        if (!build(i, a)) { fprintf(stderr, "[menu art] picture %d: not what this was written for (ROM revision?)\n", i); continue; }
        if (dump) {
            char name[64];
            snprintf(name, sizeof(name), "/picture_%02d.bmp", i);
            save_bmp(a, std::string(dump) + name);
        }
        tone_for_menu(a);
        g_art.push_back(std::move(a));
    }
    fprintf(stderr, "[menu art] built %zu picture(s) from the sprite ROMs\n", g_art.size());
}

const std::vector<MenuArt>& menu_art_all(void) { return g_art; }
