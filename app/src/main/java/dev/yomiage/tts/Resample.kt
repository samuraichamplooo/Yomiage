package dev.yomiage.tts

/** Changes a recording's sample rate (Supertonic speaks at its own rate; playback is 24 kHz). */
object Resample {
    fun to(src: FloatArray, from: Int, to: Int): FloatArray {
        if (from == to || from <= 0 || src.isEmpty()) return src
        val n = (src.size.toLong() * to / from).toInt().coerceAtLeast(1)
        val out = FloatArray(n)
        val step = from.toDouble() / to
        for (i in 0 until n) {
            val x = i * step
            val j = x.toInt()
            val f = (x - j).toFloat()
            val a = src[j.coerceAtMost(src.size - 1)]
            val c = src[(j + 1).coerceAtMost(src.size - 1)]
            out[i] = a + (c - a) * f
        }
        return out
    }
}
