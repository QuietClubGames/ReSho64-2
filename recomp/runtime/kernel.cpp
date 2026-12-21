// Hand-written versions of the functions that use CPU control instructions N64Recomp can't
// translate (listed as "ignored" in sams64_2.toml). Each one mirrors the original MIPS code.
// Addresses are for Samurai Shodown 64: Warriors Rage (MAME set sams64_2).
#include <cstdio>
#include "kernel.h"
#include "hw.h"
#include <cstring>
#include <cstdlib>

extern "C" {

// 80107A30: write one TLB entry from a table row at a0 (the same routine as Samurai Shodown 64's 800C9F90):
//   [0] flag bits added to both EntryLo values, [4] index, [8] page mask, [0xC] virtual address
//   (EntryHi, masked to 0xFFFFE000), [0x10] / [0x14] physical address of the even / odd page.
//   EntryLo = ((phys >> 6) & 0x07FFFFC0) + flags.
// It saves t0-t3 but "restores" t3 and t2 from a0+0x2C / a0+0x28 rather than the stack; kept as is.
void func_80107A30(uint8_t* rdram, recomp_context* ctx) {
    (void)rdram;
    const gpr t0 = ctx->r8, t1 = ctx->r9;
    const uint32_t index = (uint32_t)MEM_W(0x04, ctx->r4);
    const uint32_t mask  = (uint32_t)MEM_W(0x08, ctx->r4);
    const uint32_t va    = (uint32_t)MEM_W(0x0C, ctx->r4) & 0xFFFFE000u;
    const uint32_t phys0 = (uint32_t)MEM_W(0x10, ctx->r4) & 0xFFFFF000u;
    const uint32_t phys1 = (uint32_t)MEM_W(0x14, ctx->r4) & 0xFFFFF000u;
    hw_tlb_write(index, mask, va, phys0, phys1);
    ctx->r11 = MEM_W(0x2C, ctx->r4);
    ctx->r10 = MEM_W(0x28, ctx->r4);
    ctx->r9 = t1;
    ctx->r8 = t0;
}

// 80107AB8: set the cache mode in Config. Caches don't exist in the recomp: nothing to do
// (the original leaves the new Config value in a0).
void func_80107AB8(uint8_t* rdram, recomp_context* ctx) { (void)rdram; (void)ctx; }

// 80107ADC: invalidate both caches and set the cache mode. Leaves a0 = a1 = 0x80002000, a2 = 0x10.
void func_80107ADC(uint8_t* rdram, recomp_context* ctx) {
    (void)rdram;
    ctx->r4 = (gpr)(int32_t)0x80002000u;
    ctx->r5 = (gpr)(int32_t)0x80002000u;
    ctx->r6 = 0x10;
}

// 80107B3C, 80107B80, 80107BC4: flush the instruction cache / the data cache / set the cache mode and
// flush the instruction cache. They save and restore the registers they use. Nothing to do.
void func_80107B3C(uint8_t* rdram, recomp_context* ctx) { (void)rdram; (void)ctx; }
void func_80107B80(uint8_t* rdram, recomp_context* ctx) { (void)rdram; (void)ctx; }
void func_80107BC4(uint8_t* rdram, recomp_context* ctx) { (void)rdram; (void)ctx; }

// 80100000, the game's exception handler, is never called as a function: the runtime delivers
// interrupts itself (hw.cpp, hw_events). An empty stand-in keeps the function table complete.
void func_80100000(uint8_t* rdram, recomp_context* ctx) { (void)rdram; (void)ctx; }

// 80100D3C: the game's crash screen (register dump, "INTRRUPT" ...), which the exception handler jumps to
// for anything but an interrupt. It reads the FPU's implementation register, which N64Recomp can't
// translate; in the recomp a CPU exception can't happen this way, so reaching it means something is wrong.
void func_80100D3C(uint8_t* rdram, recomp_context* ctx) {
    (void)rdram;
    fprintf(stderr, "[crash] the game's crash screen was called (a0=%08X a1=%08X a2=%08X)\n",
            (uint32_t)ctx->r4, (uint32_t)ctx->r5, (uint32_t)ctx->r6);
    fflush(stderr);
    exit(3);
}

// (Widescreen: Samurai Shodown 64 widens its stage visibility test (800C709C) here. Warriors Rage needs none:
// its view record (gp+0x3344 = 0x80201290; distance 512 at +0x98, left / right -238.7 / 238.7 at +0xB0 / +0xB4)
// is read only by func_80106998 and the tests it calls, which nothing calls, and in two stages' fights no stage
// piece came or went inside a 16:9 picture (SAMS64_2_LOGMODELS: only effects, and near/far model swaps). With
// nothing widened, online play needs no fixed factor either.)

// ---- BIOS service routines (BIOS 0x8000+) ----

// 9FC08100: write a TLB entry. a0 = virtual address (EntryHi), a1 = physical address of the
// even page (odd page = a1 + 16 MB), a2 = index, a3 = page mask.
//   EntryLo0 = (a1 >> 6) | 0x17 ; EntryLo1 = EntryLo0 + 0x40000
void func_9FC08100(uint8_t* rdram, recomp_context* ctx) {
    (void)rdram;
    uint32_t phys0 = (uint32_t)ctx->r5 & ~0xFFFu;
    ctx->r8 = (gpr)(int32_t)(uint32_t)ctx->r4;      // leaves t0 = a0, as the original does
    ctx->r10 = 0x40000;                              // t2
    hw_tlb_write((uint32_t)ctx->r6, (uint32_t)ctx->r7, (uint32_t)ctx->r4, phys0, phys0 + 0x01000000u);
}

// 9FC09300: turn caches on (Config, no-op here), map 4 TLB pairs, then write the
// framebuffer control bytes at 0xD0000000 = 01, [2] = 00, [3] = 02. Returns via t1 = ra.
void func_9FC09300(uint8_t* rdram, recomp_context* ctx) {
    gpr ra = ctx->r31;
    ctx->r9 = ra;                                    // t1
    ctx->r23 = 8;                                    // s7
    struct { uint32_t va, pa, index; } maps[] = {
        {0xC0000000u, 0x20000000u, 0}, {0xD0000000u, 0x30000000u, 1},
        {0xE0000000u, 0x60000000u, 4}, {0x60000000u, 0xC0000000u, 7},
    };
    for (auto& m : maps) {
        ctx->r4 = (gpr)(int32_t)m.va; ctx->r5 = (gpr)(int32_t)m.pa;
        ctx->r6 = m.index;            ctx->r7 = 0x01FFE000;
        func_9FC08100(rdram, ctx);
    }
    ctx->r12 = 2; ctx->r10 = (gpr)(int32_t)0xD0000000u; ctx->r11 = 1;
    MEM_B(0, ctx->r10) = 1;
    MEM_B(2, ctx->r10) = 0;
    MEM_B(3, ctx->r10) = 2;
    ctx->r31 = ra;
}

// 9FC09B04: set the cache mode in Config. Caches don't exist in the recomp: nothing to do.
void func_9FC09B04(uint8_t* rdram, recomp_context* ctx) { (void)rdram; (void)ctx; }

// 9FC09B24: invalidate/write back both caches, set the cache mode. Nothing to do.
void func_9FC09B24(uint8_t* rdram, recomp_context* ctx) { (void)rdram; (void)ctx; }

} // extern "C"
