// Reproducible instrumented target used by the live-capture CI job.
// It emits real Tracy zones on the default profiler port (8086) so the
// adapter's capture -> export -> summarize path runs against a live host
// instead of a stub. No commercial licence or user session is required.
#include "tracy/Tracy.hpp"

#include <chrono>
#include <cstdlib>
#include <thread>

int main(int argc, char** argv) {
    const int interval_ms = argc > 1 ? std::atoi(argv[1]) : 50;
    for (;;) {
        ZoneScoped;
        // Deterministic CPU work so the zone has a measurable duration.
        volatile long accumulator = 0;
        for (long i = 0; i < 20000; ++i) accumulator += i;
        std::this_thread::sleep_for(std::chrono::milliseconds(interval_ms));
        FrameMark;
    }
    return 0;
}
