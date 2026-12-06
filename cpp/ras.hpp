#pragma once
#include <vector>
#include <optional>
#include <cstdint>
#include <stdexcept>
class RAS{
 unsigned depth;std::vector<std::uint64_t> stack;
public:
 explicit RAS(unsigned d=16):depth(d){if(!d)throw std::invalid_argument("depth");}
 void push(std::uint64_t a){if(stack.size()==depth)stack.erase(stack.begin());stack.push_back(a);}
 std::optional<std::uint64_t> pop(){if(stack.empty())return {};auto a=stack.back();stack.pop_back();return a;}
 auto checkpoint()const{return stack;}
 void restore(const std::vector<std::uint64_t>& s){if(s.size()>depth)throw std::invalid_argument("snapshot");stack=s;}
};
