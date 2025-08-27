import a_words from "./words/all/a.json"
import b_words from "./words/all/b.json"
import c_words from "./words/all/c.json"
import d_words from "./words/all/d.json"
import e_words from "./words/all/e.json"
import f_words from "./words/all/f.json"
import g_words from "./words/all/g.json"
import j_words from "./words/all/j.json"
import i_words from "./words/all/i.json"
import k_words from "./words/all/k.json"
import l_words from "./words/all/l.json"
import m_words from "./words/all/m.json"
import n_words from "./words/all/n.json"
import o_words from "./words/all/o.json"
import p_words from "./words/all/p.json"
import q_words from "./words/all/q.json"
import r_words from "./words/all/r.json"
import s_words from "./words/all/s.json"
import t_words from "./words/all/t.json"
import u_words from "./words/all/u.json"
import v_words from "./words/all/v.json"
import w_words from "./words/all/w.json"
import x_words from "./words/all/x.json"
import y_words from "./words/all/y.json"
import z_words from "./words/all/z.json"

function fetch_word(word, start){
  let index = 0
  switch(start){
    case 'a':
      index = a_words["words"].indexOf(word)
      return a_words.data[index]

    case 'b':
      index = b_words["words"].indexOf(word)
      return b_words.data[index]


    case 'c':
       index = c_words["words"].indexOf(word)
      return c_words.data[index]


    case 'd':
       index = d_words["words"].indexOf(word)
      return d_words.data[index]


    case 'e':
       index = e_words["words"].indexOf(word)
      return e_words.data[index]


    case 'f':
       index = f_words["words"].indexOf(word)
      return f_words.data[index]


    case 'g':
       index = g_words["words"].indexOf(word)
      return g_words.data[index]


    case 'h':
       index = h_words["words"].indexOf(word)
      return h_words.data[index]


    case 'i':
       index = i_words["words"].indexOf(word)
      return i_words.data[index]


    case 'j':
       index = j_words["words"].indexOf(word)
      return j_words.data[index]


    case 'k':
       index = k_words["words"].indexOf(word)
      return k_words.data[index]


    case 'l':
       index = l_words["words"].indexOf(word)
      return l_words.data[index]


    case 'm':
       index = m_words["words"].indexOf(word)
      return m_words.data[index]


    case 'n':
       index = n_words["words"].indexOf(word)
      return n_words.data[index]


    case 'o':
       index = o_words["words"].indexOf(word)
      return o_words.data[index]


    case 'p':
       index = p_words["words"].indexOf(word)
      return p_words.data[index]


    case 'q':
       index = q_words["words"].indexOf(word)
      return q_words.data[index]


    case 'r':
       index = r_words["words"].indexOf(word)
      return r_words.data[index]


    case 's':
       index = s_words["words"].indexOf(word)
      return s_words.data[index]


    case 't':
       index = t_words["words"].indexOf(word)
      return t_words.data[index]


    case 'u':
       index = u_words["words"].indexOf(word)
      return u_words.data[index]


    case 'v':
       index = v_words["words"].indexOf(word)
      return v_words.data[index]


    case 'w':
       index = w_words["words"].indexOf(word)
      return w_words.data[index]


    case 'x':
       index = x_words["words"].indexOf(word)
      return x_words.data[index]


    case 'y':
       index = y_words["words"].indexOf(word)
      return y_words.data[index]


    case 'z':
       index = z_words["words"].indexOf(word)
      return z_words.data[index]
  }
}

export { fetch_word }