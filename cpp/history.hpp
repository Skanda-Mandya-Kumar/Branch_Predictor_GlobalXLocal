#pragma once
#include <stdexcept>
#include <cstdint>
inline unsigned history_mask(unsigned bits){if(bits<1||bits>20)throw std::invalid_argument("history bits must be 1..20");return (1u<<bits)-1;}
inline unsigned shift_history(unsigned h,bool t,unsigned mask){return ((h<<1)|unsigned(t))&mask;}
