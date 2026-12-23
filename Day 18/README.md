# Day 18 – Mobile Testing Fundamentals

## Overview

This project focuses on mobile application testing fundamentals, including mobile testing checklists, test case preparation, Android emulator setup, Appium environment configuration and mobile testing strategy.

The objective is to understand the mobile testing process and perform basic Android application inspection using Appium Inspector.

## 1. Mobile Testing Fundamentals

Mobile testing verifies that mobile applications function correctly across different devices, screen sizes, operating systems and network conditions.

### Types of Mobile Applications

- **Native Applications:** Developed specifically for Android or iOS
- **Web Applications:** Accessed through mobile web browsers
- **Hybrid Applications:** Combine native and web technologies

### Types of Mobile Testing

- Functional Testing
- UI Testing
- Usability Testing
- Compatibility Testing
- Performance Testing
- Security Testing
- Installation and Update Testing
- Network Testing
- Interruption Testing

## 2. Mobile Testing Checklist

The mobile testing checklist covers:

- Installation and uninstallation
- Application updates
- Screen sizes and resolutions
- Operating system compatibility
- Network conditions
- Battery and memory usage
- Interruptions such as calls, SMS and notifications
- Permissions such as camera, location and storage
- Gestures such as swipe and pinch-to-zoom
- Portrait and landscape orientation

## 3. Mobile Application Test Cases

A total of **55 mobile test cases** were prepared.

The test cases cover:

1. Installation and Uninstallation
2. Application Updates
3. Screen Sizes and Resolutions
4. Operating System Compatibility
5. Network Conditions
6. Battery and Memory Usage
7. Interruptions
8. Permissions
9. Gestures
10. Screen Orientation
11. Mobile-Specific Application Scenarios

The test cases include test scenarios, test steps, expected results and fields for recording actual results and execution status.

## 4. Android Emulator Setup

### Tools Installed

- Android Studio
- Android SDK
- Android Emulator
- Android Virtual Device (AVD)

### Setup Activities

1. Installed Android Studio.
2. Installed the required Android SDK components.
3. Created an Android Virtual Device.
4. Launched the Android emulator.
5. Verified basic navigation and screen orientation.
6. Checked emulator functionality.

**AVD Created:** Medium_Phone_API_37.0

## 5. Appium Environment Setup

### Tools and Components

- Node.js
- npm
- Appium
- UiAutomator2 Driver
- Appium Inspector
- Android SDK
- Android Emulator

### Setup Activities

1. Installed Node.js and verified the installation.
2. Installed Appium using npm.
3. Installed the UiAutomator2 driver.
4. Configured Android SDK environment variables.
5. Verified emulator connectivity using ADB.
6. Started the Appium server.
7. Configured Android capabilities in Appium Inspector.
8. Established an Appium session with the Android emulator.
9. Inspected Android Settings UI elements.10
10. Verified text entry and search functionality using Appium Inspector.

### Sample Capabilities Used

- `platformName`: Android
- `appium:automationName`: UiAutomator2
- `appium:deviceName`: Medium Phone
- `appium:udid`: emulator-5554
- `appium:appActivity`: com.android.settings.Settings

### Appium Verification

- Successfully connected Appium Inspector to the emulator.
- Inspected Android Settings UI hierarchy.
- Identified UI elements and locator strategies.
- Entered search text using Appium Inspector.
- Verified search results for Wi-Fi and Bluetooth.

## 6. Mobile Testing Strategy

The mobile testing strategy covers:

- Understanding application requirements.
- Identifying supported devices and OS versions.
- Preparing test scenarios and test cases.
- Performing functional and UI testing.
- Testing device and OS compatibility.
- Checking network conditions and interruptions.
- Verifying permissions and device features.
- Performing manual and automation testing.
- Reporting defects and performing regression testing.

### Real Devices vs Emulators

**Real Devices:** Useful for validating actual hardware behaviour, battery usage, GPS, camera and network connectivity.

**Emulators:** Useful for testing application functionality, screen sizes, OS versions and basic interactions.

### Automation Approach

Appium can be used for mobile automation testing through its WebDriver-based interface. Appium Inspector helps inspect UI elements and identify locators for automation.

## 7. Tools Used

| Tool | Purpose |
|---|---|
| Android Studio | Android development and emulator setup |
| Android Emulator | Virtual Android device testing |
| Node.js | Runtime required for Appium |
| npm | Package management |
| Appium | Mobile automation testing |
| UiAutomator2 | Android automation driver |
| Appium Inspector | UI element inspection |
| ADB | Android device communication |
| BrowserStack | Cloud-based device testing |

## 8. Project Deliverables

1. Mobile Testing Checklist
2. 55 Mobile Application Test Cases
3. Android Emulator Setup
4. Appium Environment Setup
5. Mobile Testing Strategy
6. README with Mobile Testing Guide

## Conclusion

This project provided practical exposure to mobile testing fundamentals, Android emulator configuration and basic mobile UI inspection using Appium Inspector.

It covered the preparation of mobile test cases, understanding of mobile testing scenarios and configuration of an Android automation environment.
