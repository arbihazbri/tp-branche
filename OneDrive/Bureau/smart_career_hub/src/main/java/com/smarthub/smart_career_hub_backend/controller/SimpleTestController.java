package com.smarthub.smart_career_hub_backend.controller;

import org.springframework.web.bind.annotation.*;

@RestController
public class SimpleTestController {

    @GetMapping("/test")
    public String test() {
        return "✅ Application is running!";
    }

    @GetMapping("/ai-test")
    public String aiTest() {
        return "✅ AI Test endpoint works!";
    }
}