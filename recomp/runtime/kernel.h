// Hand-written replacements for functions that use CPU control instructions.
// N64Recomp skips these (see [patches] ignored in sams64_2.toml), so the runtime provides them
// (runtime/kernel.cpp). tools/find_kernel_funcs.py lists which functions need this.
#ifndef SAMS64_2_KERNEL_H
#define SAMS64_2_KERNEL_H

#include "recomp.h"

#ifdef __cplusplus
extern "C" {
#endif

// Game code
void func_80100000(uint8_t* rdram, recomp_context* ctx); // the exception handler (stand-in; see kernel.cpp)
void func_80100D3C(uint8_t* rdram, recomp_context* ctx); // the crash screen (stand-in)
void func_80107A30(uint8_t* rdram, recomp_context* ctx); // write a TLB entry from a table row
void func_80107AB8(uint8_t* rdram, recomp_context* ctx); // set cache mode
void func_80107ADC(uint8_t* rdram, recomp_context* ctx); // invalidate caches + set cache mode
void func_80107B3C(uint8_t* rdram, recomp_context* ctx); // flush instruction cache
void func_80107B80(uint8_t* rdram, recomp_context* ctx); // flush data cache
void func_80107BC4(uint8_t* rdram, recomp_context* ctx); // set cache mode + flush instruction cache

// BIOS service routines
void func_9FC08100(uint8_t* rdram, recomp_context* ctx); // write a TLB entry
void func_9FC09300(uint8_t* rdram, recomp_context* ctx); // cache mode + TLB setup + fb control
void func_9FC09B04(uint8_t* rdram, recomp_context* ctx); // set cache mode
void func_9FC09B24(uint8_t* rdram, recomp_context* ctx); // flush caches + set cache mode

#ifdef __cplusplus
}
#endif

#endif
