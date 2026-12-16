// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from my_interfaces:msg/SensorData.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "my_interfaces/msg/sensor_data.hpp"


#ifndef MY_INTERFACES__MSG__DETAIL__SENSOR_DATA__BUILDER_HPP_
#define MY_INTERFACES__MSG__DETAIL__SENSOR_DATA__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "my_interfaces/msg/detail/sensor_data__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace my_interfaces
{

namespace msg
{

namespace builder
{

class Init_SensorData_value
{
public:
  explicit Init_SensorData_value(::my_interfaces::msg::SensorData & msg)
  : msg_(msg)
  {}
  ::my_interfaces::msg::SensorData value(::my_interfaces::msg::SensorData::_value_type arg)
  {
    msg_.value = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_interfaces::msg::SensorData msg_;
};

class Init_SensorData_name
{
public:
  Init_SensorData_name()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_SensorData_value name(::my_interfaces::msg::SensorData::_name_type arg)
  {
    msg_.name = std::move(arg);
    return Init_SensorData_value(msg_);
  }

private:
  ::my_interfaces::msg::SensorData msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_interfaces::msg::SensorData>()
{
  return my_interfaces::msg::builder::Init_SensorData_name();
}

}  // namespace my_interfaces

#endif  // MY_INTERFACES__MSG__DETAIL__SENSOR_DATA__BUILDER_HPP_
