#version 150

#moj_import <fog.glsl>

uniform sampler2D Sampler0;

uniform vec4 ColorModulator;
uniform float FogStart;
uniform float FogEnd;
uniform vec4 FogColor;

in float vertexDistance;
in vec4 vertexColor;
in vec2 texCoord0;

out vec4 fragColor;

// 글꼴 텍스처를 화면 크기로 줄일 때 픽셀을 건너뛰지 않고 덮는 영역의 평균을 구한다.
float text_coverage(sampler2D font, vec2 uv) {
    vec2 size = vec2(textureSize(font, 0));
    vec2 pos = uv * size;
    // 화면 한 픽셀이 덮는 텍셀 수. 너무 먼 글자는 옆 글자가 섞이지 않도록 제한한다.
    vec2 area = clamp(vec2(length(vec2(dFdx(pos.x), dFdy(pos.x))),
                         length(vec2(dFdx(pos.y), dFdy(pos.y)))), 1.0, 6.0);
    if (max(area.x, area.y) <= 1.01) {
        return texture(font, uv).r;
    }

    // 덮는 영역과 겹치는 넓이만큼 텍셀마다 가중치를 준다.
    vec2 lo = pos - area * 0.5;
    vec2 hi = pos + area * 0.5;
    ivec2 first = ivec2(floor(lo));
    ivec2 last = ivec2(ceil(hi)) - 1;
    ivec2 limit = textureSize(font, 0) - 1;
    float sum = 0.0;
    for (int y = first.y; y <= last.y; y++) {
        float wy = min(hi.y, float(y + 1)) - max(lo.y, float(y));
        for (int x = first.x; x <= last.x; x++) {
            float wx = min(hi.x, float(x + 1)) - max(lo.x, float(x));
            sum += texelFetch(font, clamp(ivec2(x, y), ivec2(0), limit), 0).r * wx * wy;
        }
    }
    return sum / (area.x * area.y);
}

void main() {
    // 색은 그대로 두고 투명도에만 적용해 얇은 획의 가장자리가 어두워지지 않게 한다.
    vec4 color = vec4(1.0, 1.0, 1.0, text_coverage(Sampler0, texCoord0)) * vertexColor * ColorModulator;
    if (color.a < 0.1) {
        discard;
    }
    fragColor = linear_fog(color, vertexDistance, FogStart, FogEnd, FogColor);
}
