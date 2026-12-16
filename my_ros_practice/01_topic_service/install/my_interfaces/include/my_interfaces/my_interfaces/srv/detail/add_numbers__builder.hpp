// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from my_interfaces:srv/AddNumbers.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "my_interfaces/srv/add_numbers.hpp"


#ifndef MY_INTERFACES__SRV__DETAIL__ADD_NUMBERS__BUILDER_HPP_
#define MY_INTERFACES__SRV__DETAIL__ADD_NUMBERS__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "my_interfaces/srv/detail/add_numbers__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace my_interfaces
{

namespace srv
{

namespace builder
{

class Init_AddNumbers_Request_b
{
public:
  explicit Init_AddNumbers_Request_b(::my_interfaces::srv::AddNumbers_Request & msg)
  : msg_(msg)
  {}
  ::my_interfaces::srv::AddNumbers_Request b(::my_interfaces::srv::AddNumbers_Request::_b_type arg)
  {
    msg_.b = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_interfaces::srv::AddNumbers_Request msg_;
};

class Init_AddNumbers_Request_a
{
public:
  Init_AddNumbers_Request_a()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_AddNumbers_Request_b a(::my_interfaces::srv::AddNumbers_Request::_a_type arg)
  {
    msg_.a = std::move(arg);
    return Init_AddNumbers_Request_b(msg_);
  }

private:
  ::my_interfaces::srv::AddNumbers_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_interfaces::srv::AddNumbers_Request>()
{
  return my_interfaces::srv::builder::Init_AddNumbers_Request_a();
}

}  // namespace my_interfaces


namespace my_interfaces
{

namespace srv
{

namespace builder
{

class Init_AddNumbers_Response_result
{
public:
  Init_AddNumbers_Response_result()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::my_interfaces::srv::AddNumbers_Response result(::my_interfaces::srv::AddNumbers_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_interfaces::srv::AddNumbers_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_interfaces::srv::AddNumbers_Response>()
{
  return my_interfaces::srv::builder::Init_AddNumbers_Response_result();
}

}  // namespace my_interfaces


namespace my_interfaces
{

namespace srv
{

namespace builder
{

class Init_AddNumbers_Event_response
{
public:
  explicit Init_AddNumbers_Event_response(::my_interfaces::srv::AddNumbers_Event & msg)
  : msg_(msg)
  {}
  ::my_interfaces::srv::AddNumbers_Event response(::my_interfaces::srv::AddNumbers_Event::_response_type arg)
  {
    msg_.response = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_interfaces::srv::AddNumbers_Event msg_;
};

class Init_AddNumbers_Event_request
{
public:
  explicit Init_AddNumbers_Event_request(::my_interfaces::srv::AddNumbers_Event & msg)
  : msg_(msg)
  {}
  Init_AddNumbers_Event_response request(::my_interfaces::srv::AddNumbers_Event::_request_type arg)
  {
    msg_.request = std::move(arg);
    return Init_AddNumbers_Event_response(msg_);
  }

private:
  ::my_interfaces::srv::AddNumbers_Event msg_;
};

class Init_AddNumbers_Event_info
{
public:
  Init_AddNumbers_Event_info()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_AddNumbers_Event_request info(::my_interfaces::srv::AddNumbers_Event::_info_type arg)
  {
    msg_.info = std::move(arg);
    return Init_AddNumbers_Event_request(msg_);
  }

private:
  ::my_interfaces::srv::AddNumbers_Event msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_interfaces::srv::AddNumbers_Event>()
{
  return my_interfaces::srv::builder::Init_AddNumbers_Event_info();
}

}  // namespace my_interfaces

#endif  // MY_INTERFACES__SRV__DETAIL__ADD_NUMBERS__BUILDER_HPP_
