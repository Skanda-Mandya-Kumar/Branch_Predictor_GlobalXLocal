#pragma once
#include <deque>
#include <vector>
#include <stdexcept>
#include "history.hpp"
class SpecHistory{
 struct Entry{unsigned tag,old;bool pred;};std::deque<Entry> pending;unsigned mask,h=0,next=0;
public:
 explicit SpecHistory(unsigned bits=8):mask(history_mask(bits)){}
 unsigned history()const{return h;}
 unsigned predict(bool t){unsigned tag=next++;pending.push_back({tag,h,t});h=shift_history(h,t,mask);return tag;}
 std::vector<unsigned> resolve(unsigned tag,bool actual){if(pending.empty()||pending.front().tag!=tag)throw std::invalid_argument("resolve in order");auto e=pending.front();pending.pop_front();std::vector<unsigned> killed;if(e.pred!=actual){for(auto x:pending)killed.push_back(x.tag);pending.clear();h=shift_history(e.old,actual,mask);}return killed;}
};
