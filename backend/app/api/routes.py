from flask import Blueprint, request, jsonify
from app.services.parser import build_matrices
from app.services.math_solver import solve_linear_system
from app.utils.exceptions import EquationParsingError, MathSingularMatrixError

api_bp = Blueprint('api', __name__)

@api_bp.route("/solve", methods=["POST"])
def solve():
    try:
        data = request.get_json()
        if not data or "equations" not in data:
            return jsonify({"error": "No equations provided"}), 400

        # parse equations and build matrices
        A, B, vars_list = build_matrices(data["equations"])

        # perform operations
        result = solve_linear_system(A, B, vars_list)

        response = {
            "variables": vars_list,
            "A": A,
            "B": B,
            "L": result["L"],
            "U": result["U"],
            "y": result["y"],
            "x": result["x"],
            "steps": result["steps"]
        }

        return jsonify(response), 200

    except (EquationParsingError, MathSingularMatrixError) as e:
        return jsonify({"error": str(e)}), 400

    except Exception as e:
        return jsonify({"error": f"Internal Server Error: {str(e)}"}), 500