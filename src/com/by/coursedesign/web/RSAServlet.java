package com.by.coursedesign.web;

import com.google.gson.Gson;

import javax.servlet.ServletContext;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.IOException;
import java.util.HashMap;

/**
 * @Author Baiyu
 * @Time 2023/6/25 15:17
 * @StudentNumber 2018217662
 * @Description
 */
public class RSAServlet extends BasicServlet{
    
    
    /**
     * 将公钥发送给客户端
     * @param request
     * @param response
     */
    public void getKey(HttpServletRequest request, HttpServletResponse response) {
        response.setContentType("application/json;charset=utf-8");

        ServletContext servletContext = request.getServletContext();
        try (InputStream inputStream = servletContext.getResourceAsStream("/WEB-INF/publicKey.pem");
             BufferedReader reader = inputStream == null ? null : new BufferedReader(new InputStreamReader(inputStream))) {
            if (reader == null) {
                response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
                response.getWriter().write("{\"msg\":\"public key file not found\"}");
                return;
            }

            StringBuilder pemContent = new StringBuilder();
            String line;
            while ((line = reader.readLine()) != null) {
                pemContent.append(line);
            }
            HashMap<String, String> keyMap = new HashMap<>();
            keyMap.put("public_key", pemContent.toString());
            Gson gson = new Gson();
            response.getWriter().write(gson.toJson(keyMap));
        } catch (IOException e) {
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            try {
                response.getWriter().write("{\"msg\":\"" + e.getMessage().replace("\"", "'") + "\"}");
            } catch (IOException ignored) {
            }
            e.printStackTrace();
        }
    }
}
