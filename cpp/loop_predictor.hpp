#pragma once
#include <unordered_map>
#include <cstdint>
#include <algorithm>
class LoopPredictor{
 struct Entry{unsigned trip=0,count=0,confidence=0;};std::unordered_map<std::uint64_t,Entry> entries;
public:
 bool predict(std::uint64_t pc,bool fallback)const{auto i=entries.find(pc);if(i==entries.end())return fallback;auto e=i->second;return e.confidence>=2&&e.trip?e.count<e.trip:fallback;}
 void update(std::uint64_t pc,bool taken){auto &e=entries[pc];if(taken)++e.count;else{e.confidence=e.count==e.trip?std::min(3u,e.confidence+1):0;e.trip=e.count;e.count=0;}}
};
