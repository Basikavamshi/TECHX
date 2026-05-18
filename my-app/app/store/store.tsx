import { create } from "zustand";
import { persist } from "zustand/middleware";
type Store = {
   user: {
      username: string;
      email: string;
   };
   isAuthenticated:boolean;
   setuser: (user: { username: string; email: string }) => void;
   logout: () => void;
};

const useStore = create<Store>()(
  persist(
    (set) => ({
      user: {
        username: "",
        email: "",
      },
      isAuthenticated: false,
      setuser: (userdata) => {
        set({ user: { username: userdata.username, email: userdata.email }, isAuthenticated: true });
      },
      logout: () => {
        set({ user: { username: "", email: "" }, isAuthenticated: false });
      },
    }),
    {
      name: "techx_user",
    }
  )
);

export default useStore;