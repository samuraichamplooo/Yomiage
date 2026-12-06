package dev.yomiage.tts

import kotlin.math.abs
import kotlin.math.max
import kotlin.math.min

/** Cuts one long recording of several sentences back into one piece per sentence. */
object SpeechCuts {
    /**
     * Splits [all] in proportion to [weights] (characters per sentence), moving each cut to the
     * quietest moment nearby so it lands in the pause between sentences rather than mid-word.
     */
    fun split(all: FloatArray, weights: List<Int>, sr: Int): List<FloatArray> {
        if (weights.size <= 1) return listOf(all)
        val total = weights.sum().coerceAtLeast(1).toDouble()
        val win = sr * 30 / 1000          // listen in 30 ms windows
        val step = max(1, sr / 200)       // every 5 ms
        val cuts = IntArray(weights.size - 1)
        var acc = 0
        var prev = 0
        for (k in 0 until weights.size - 1) {
            acc += weights[k]
            val expected = (all.size * (acc / total)).toInt()
            val shorter = min(weights[k], weights[k + 1]) / total * all.size
            val reach = max(sr * 0.35, shorter * 0.3).toInt().coerceAtMost(sr * 3)
            val lo = max(prev + win, expected - reach)
            val hi = min(all.size - win, expected + reach)
            var best = expected.coerceIn(prev, all.size)
            var bestScore = Double.MAX_VALUE
            var p = lo
            while (p + win <= hi) {
                var e = 0.0
                var q = p
                while (q < p + win) {
                    e += all[q] * all[q]
                    q += 2
                }
                // Among quiet spots, the one closest to where the cut is expected.
                val score = e * (1.0 + 0.5 * abs(p + win / 2 - expected) / reach.coerceAtLeast(1))
                if (score < bestScore) {
                    bestScore = score
                    best = p + win / 2
                }
                p += step
            }
            cuts[k] = best.coerceIn(prev, all.size)
            prev = cuts[k]
        }
        val out = ArrayList<FloatArray>(weights.size)
        var start = 0
        for (c in cuts) {
            out.add(all.copyOfRange(start, c))
            start = c
        }
        out.add(all.copyOfRange(start, all.size))
        return out.map { if (it.isEmpty()) FloatArray(sr / 50) else it }
    }
}
