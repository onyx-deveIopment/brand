"""Letter shapes for the curved DEVELOPMENT text. Each function returns contours
in local coordinates (top left = 0,0). A contour is a list of (x, y, corner radius)."""


def box(x0, y0, x1, y1, tl=0, tr=0, br=0, bl=0):
    return [(x0, y0, tl), (x1, y0, tr), (x1, y1, br), (x0, y1, bl)]


def poly(*pts):
    return [(x, y, 0) for x, y in pts]


def D(w, h, s, r, q):
    return [box(0, 0, w, h, 0, r, r, 0), box(s, s, w - s, h - s, 0, q, q, 0)]


def O(w, h, s, r, q):
    return [box(0, 0, w, h, r, r, r, r), box(s, s, w - s, h - s, q, q, q, q)]


def P(w, h, s, r, q, m):
    return [[(0, 0, 0), (w, 0, r), (w, m, r), (s, m, 0), (s, h, 0), (0, h, 0)],
            box(s, s, w - s, m - s, 0, q, q, 0)]


def E(w, h, s, m, k):
    return [poly((0, 0), (w, 0), (w, s), (s, s), (s, m), (k, m), (k, m + s),
                 (s, m + s), (s, h - s), (w, h - s), (w, h), (0, h))]


def L(w, h, s):
    return [poly((0, 0), (s, 0), (s, h - s), (w, h - s), (w, h), (0, h))]


def V(w, h, s, m, b):
    c = w / 2
    return [poly((0, 0), (s, 0), (c, m), (w - s, 0), (w, 0), (c + b, h), (c - b, h))]


def M(w, h, s, i, m, n, b, a):
    c = w / 2
    return [poly((i, 0), (i + s, 0), (c, m), (w - i - s, 0), (w - i, 0), (w, h), (w - s, h),
                 (w - a, n), (c + b, h), (c - b, h), (a, n), (s, h), (0, h))]


def N(w, h, s, m):
    return [poly((0, 0), (s, 0), (w - s, m), (w - s, 0), (w, 0), (w, h),
                 (w - s, h), (s, h - m), (s, h), (0, h))]


def T(w, h, s):
    c = w / 2
    return [poly((0, 0), (w, 0), (w, s), (c + s / 2, s), (c + s / 2, h),
                 (c - s / 2, h), (c - s / 2, s), (0, s))]
