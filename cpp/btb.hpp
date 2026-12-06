#pragma once
#include <vector>
#include <list>
#include <optional>
#include <cstdint>
#include <stdexcept>
#include <utility>
class BTB{
 using Pair=std::pair<std::uint64_t,std::uint64_t>;
 std::vector<std::list<Pair>> rows; unsigned ways;
public:
 BTB(unsigned s=64,unsigned w=4):rows(s),ways(w){if(!s||!w)throw std::invalid_argument("geometry");}
 std::optional<std::uint64_t> lookup(std::uint64_t pc){auto &r=rows[(pc>>2)%rows.size()];for(auto i=r.begin();i!=r.end();++i)if(i->first==pc){auto t=i->second;r.splice(r.end(),r,i);return t;}return {};}
 void update(std::uint64_t pc,std::uint64_t target){auto &r=rows[(pc>>2)%rows.size()];r.remove_if([&](auto x){return x.first==pc;});r.emplace_back(pc,target);if(r.size()>ways)r.pop_front();}
};
