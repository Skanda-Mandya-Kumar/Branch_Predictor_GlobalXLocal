#pragma once
#include <algorithm>
#include <cstdint>
struct Counter { unsigned value=1; bool predict() const {return value>=2;} void train(bool t){value=t?std::min(3u,value+1): (value?value-1:0);} };
